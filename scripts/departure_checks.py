"""Lesson 6. Challenge the specification independently of controller behavior."""
import json
import os
from pathlib import Path
import random
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from examples.replay import MovementOnly, capture
from examples.stale_departure import Controller

LEAN = ROOT / "models/lean/StaleDeparture.lean"
TLA = ROOT / "models/tla"
SEED = 42


def generated_cases(seed):
    rng = random.Random(seed)
    pairs = []
    for index in range(1000):
        current, other = rng.sample(range(1, 10001), 2)
        pairs.append((current, other if index % 2 else current))
    return pairs


def observations(mode, pairs):
    if not pairs or any(type(n) is not int or n < 1 for pair in pairs for n in pair):
        raise ValueError("expected positive identities")
    if mode == "python":
        result = []
        for current, message in pairs:
            controller = Controller()
            if not controller.enter_eastbound(current):
                raise ValueError("entry refused")
            controller.receive_eastbound_departure(message)
            result.append(controller.eastbound_occupant or 0)
        return result
    if mode != "lean":
        raise ValueError("unknown adapter")
    with tempfile.TemporaryDirectory() as work:
        probe = Path(work) / "Probe.lean"
        probe.write_text(LEAN.read_text() + """
def main (args : List String) : IO Unit := do
  for pair in args do
    let [current, msg] := pair.splitOn "," | throw (IO.userError "bad pair")
    let remaining := StaleDeparture.receiveDeparture (some current.toNat!) msg.toNat!
    IO.println s!"OBS {remaining.getD 0}"
""")
        output = subprocess.check_output(
            ["lean", "-DwarningAsError=true", "--run", probe, *[f"{a},{b}" for a, b in pairs]],
            text=True, timeout=60)
    values = [int(n) for n in re.findall(r"^OBS (\d+)$", output, re.M)]
    if len(values) != len(pairs):
        raise ValueError("missing Lean observation")
    return values


def check_violation(output):
    summary = output.split("\n\n", 1)[0].splitlines()
    if len(summary) != 9 or summary[0] != (
            "COUNTEREXAMPLE: invariant NoConflictingGreenWithOccupant is violated, by this trace:"):
        raise ValueError("expected the eight-state safety counterexample")
    for step, action, phase, recorded in (
            (6, "Close", "AllRed", 2), (7, "ReceiveDeparture", "AllRed", 0),
            (8, "Advance", "ConflictingGreen", 0)):
        row = summary[step].strip()
        if not row.startswith(f"{step}. {action} (") or not row.endswith(
                f': departure = 1, recorded = {recorded}, phase = "{phase}", nextId = 3, physical = 2'):
            raise ValueError(f"wrong counterexample at {step}")
    return len(summary) - 1


def tlc(broken=False, weaken=False):
    with tempfile.TemporaryDirectory() as tmp:
        cfg = "StaleDepartureBroken.cfg" if broken else "StaleDeparture.cfg"
        shutil.copyfile(TLA / cfg, Path(tmp) / cfg)
        model = (TLA / "StaleDeparture.tla").read_text()
        if weaken:
            if model.count("=> physical = Empty") != 1:
                raise ValueError("expected the physical occupancy invariant")
            model = model.replace("=> physical = Empty", "=> recorded = Empty")
        (Path(tmp) / "StaleDeparture.tla").write_text(model)
        run = subprocess.run(["pdd-kit", "tool", "tla", "tlc", "--config", cfg, "StaleDeparture.tla"],
                             cwd=tmp, capture_output=True, text=True, timeout=60)
    log_dir = os.environ.get("DEPARTURE_LOG_DIR")
    if log_dir:
        name = "weakened" if weaken else "fault" if broken else "baseline"
        with (Path(log_dir) / f"{name}.log").open("x") as log:
            print(run.stdout, run.stderr, file=log)
    print(run.stdout, run.stderr, file=sys.stderr)
    if broken and not weaken and run.returncode == 1:
        return check_violation(run.stdout)
    passed = re.match(r"PASS: TLC explored all (\d+) distinct reachable states ", run.stdout)
    if run.returncode or not passed or (broken and not weaken):
        raise ValueError("unexpected TLC verdict")
    return int(passed[1])


def proof():
    if not subprocess.check_output(["lean", "--version"], text=True).startswith("Lean (version 4.19.0,"):
        raise ValueError("expected Lean 4.19.0")
    output = subprocess.check_output(["lean", "-DwarningAsError=true", LEAN], text=True, timeout=60)
    lemmas = ("matching_departure_clears_occupant", "stale_departure_preserves_occupant")
    for name in lemmas:
        if f"'StaleDeparture.{name}' depends on axioms: [propext]" not in output.splitlines():
            raise ValueError(f"missing axiom audit for {name}")
    pairs = generated_cases(SEED)
    for mode in ("python", "lean"):
        for (current, message), result in zip(pairs, observations(mode, pairs), strict=True):
            if result != (0 if current == message else current):
                raise ValueError(f"{mode} mismatch at seed {SEED}, input {(current, message)}")
    return dict(lemmas=len(lemmas), seed=SEED, pairs=len(pairs), states=tlc())


def mutation():
    baseline, fault = capture(Controller()), capture(MovementOnly())
    if (baseline[:6] != fault[:6] or baseline[6:8] != [
            ("Receive", 1, "AllRed", 2, 2), ("Blocked", 0, "AllRed", 2, 2)]
            or baseline[-1] != ("Advance", 0, "ConflictingGreen", 0, 0)
            or fault[6:] != [("Receive", 1, "AllRed", 0, 2),
                             ("Advance", 0, "ConflictingGreen", 0, 2)]):
        raise ValueError("expected stale release, unsafe advance and a valid neighboring release")
    return dict(lost_occupant=fault[6][-1], unsafe_state=tlc(broken=True),
                weakened_states=tlc(broken=True, weaken=True))


if __name__ == "__main__":
    mode, = sys.argv[1:]
    request = json.load(sys.stdin)
    if mode in ("python", "lean"):
        cases = request["cases"]
        pairs = [(int(c["occupant"]), int(c["message"])) for c in cases]
        rows = [dict(id=c["id"], actual=[str(value)])
                for c, value in zip(cases, observations(mode, pairs), strict=True)]
        print(json.dumps(dict(run=request["run"], rows=rows)))
    else:
        if subprocess.check_output(["pdd-kit", "--version"], text=True).strip() != "pdd-kit 0.0.18":
            raise ValueError("expected PDD Kit 0.0.18")
        details = {"proof": proof, "mutation": mutation}[mode]()
        print(json.dumps(dict(run=request["run"], status="pass", checks=list(details), details=details)))
