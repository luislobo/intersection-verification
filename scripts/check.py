#!/usr/bin/env python3
"""Check the starter exercises, worked proofs and deliberately broken models."""

import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import textwrap

if __package__:
    from . import challenge
else:
    import challenge

ROOT = Path(__file__).resolve().parents[1]
TLA = ROOT / "models" / "tla"
LEAN = ROOT / "models" / "lean"

SOUTH_OVERLAP = (
    "| grantSouth : Step ⟨false, false⟩ ⟨false, true⟩",
    "| grantSouth : Step ⟨true, false⟩ ⟨true, true⟩",
)

LESSONS = {
    1: ("OneWay", "OneWay", "NoConflictingGreen", "OneWay",
        *SOUTH_OVERLAP, "grantSouth"),
    2: ("Clearance", "Mixed", "NoConflictingTraffic", "Clearance",
        "| advance {g : Group} : Step twoWayNS ⟨g, true, []⟩ ⟨following twoWayNS g, false, []⟩",
        "| advance {g : Group} {xs : List Move} : Step twoWayNS ⟨g, true, xs⟩ ⟨following twoWayNS g, false, xs⟩",
        "advance"),
    3: ("Clearance", "TwoWay", "NoConflictingTraffic", "Clearance",
        "| .turn => if twoWayNS then [.left] else []",
        "| .turn => if twoWayNS then [.left, .west] else []", "turn"),
    4: ("StaleDeparture", "StaleDeparture", "NoConflictingGreenWithOccupant", "StaleDeparture",
        "if occupant = some departure then none else occupant",
        "if occupant.isSome then none else occupant", "stale_departure"),
}
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def run(command, log, *, cwd=ROOT):
    result = subprocess.run(
        command, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        text=True, encoding="utf-8", errors="replace", check=False,
    )
    log.write_text(result.stdout, encoding="utf-8")
    return result.returncode, result.stdout


def require(condition, message, output=""):
    if not condition:
        raise SystemExit(f"{message}\n{output}".rstrip())


def lean_block(worked):
    blocks = re.findall(r"^```lean\n(.*?)\n```$", worked.read_text(encoding="utf-8"), re.M | re.S)
    require(len(blocks) == 1, f"Expected one Lean block in {worked.name}.")
    return blocks[0]


def check_exercise(number, lean, evidence):
    """Try the published starter, insert the worked proof, then break its rule."""
    if number == 0:
        name, solution, theorem = "Snapshot", "00-snapshot", "east_only_safe"
        goal = "⊢ Safe { east := true, south := false }"
        old, new = "Safe ⟨true, false⟩", "Safe ⟨true, true⟩"
        failed_goal = "⊢ False"
    else:
        name, solution, theorem = "Grants", "01-grants", "step_safe"
        goal = "⊢ Safe t"
        old, new = SOUTH_OVERLAP
        failed_goal = "case grantSouth\n⊢ False"

    starter = ROOT / "exercises" / f"{name}.lean"
    source = starter.read_text(encoding="utf-8")
    status, output = run([lean, str(starter)], evidence / "starter.lean.log")
    require(status == 1 and output.count("error:") == 1 and "error: unsolved goals" in output
            and "warning:" not in output and output.count("⊢") == 1
            and output.rstrip().endswith(goal),
            f"Expected only the starter goal {goal} in {name}.lean.", output)

    worked = ROOT / "solutions" / f"{solution}.md"
    require(source.count("  skip\n") == 1, f"Expected one skip line in {name}.lean.")
    answer = source.replace("  skip\n", textwrap.indent(lean_block(worked), "  ") + "\n")
    answer += f"\n#print axioms {theorem}\n"
    solved = evidence / "Solved.lean"
    solved.write_text(answer, encoding="utf-8")
    status, output = run([lean, str(solved)], evidence / "solution.lean.log")
    require(status == 0 and "warning:" not in output,
            f"Worked proof in {worked.name} failed.", output)
    check_axioms(output, theorem)

    require(answer.count(old) == 1, f"Expected one mutation target in {name}.lean.")
    broken = evidence / "ExerciseBroken.lean"
    broken.write_text(answer.replace(old, new), encoding="utf-8")
    status, output = run([lean, str(broken)], evidence / "exercise-broken.lean.log")
    require(status == 1 and output.count("error:") == 1
            and f"error: unsolved goals\n{failed_goal}\n" in output,
            f"Expected the two-green failure in {name}.lean.", output)
    print(f"Lesson {number}. Lean reproduced the starter goal, accepted {theorem} "
          "and rejected two greens.")


def check_axioms(output, theorem=None):
    reports = re.findall(
        r"^'([^']+)' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])$",
        output, re.MULTILINE,
    )
    require(reports and (theorem is None or any(name == theorem for name, _ in reports)),
            "Lean did not report the expected theorem dependencies.", output)
    for _, listed in reports:
        require(not listed or set(listed.split(", ")) <= ALLOWED_AXIOMS,
                "Unexpected Lean axiom.", output)


def check_grant_effect(lean, tlc, evidence):
    """A no-op east grant preserves safety but fails the promised transition."""
    solved = (evidence / "Solved.lean").read_text(encoding="utf-8")
    east = "| grantEast : Step ⟨false, false⟩ ⟨true, false⟩"
    require(solved.count(east) == 1, "Expected grantEast to turn only east green in Grants.lean.")
    stuck = solved.replace(east, "| grantEast : Step ⟨false, false⟩ ⟨false, false⟩")
    claim = lean_block(ROOT / "foundations" / "06-all-red.md")
    effect = f"\n{claim}\n#print axioms east_grant\n"

    for config, source, theorem in [
        ("AllRedSafety", stuck, "step_safe"),
        ("AllRedEffect", stuck + effect, "east_grant"),
        ("GrantEffect", solved + effect, "east_grant"),
    ]:
        status, trace = run(
            tlc + ["-metadir", str(evidence / config), "-config", f"{config}.cfg", "GrantEffect.tla"],
            evidence / f"{config}.tlc.log", cwd=TLA,
        )
        proof = evidence / f"{config}.lean"
        proof.write_text(source, encoding="utf-8")
        code, output = run([lean, str(proof)], evidence / f"{config}.lean.log")
        if config == "AllRedEffect":
            after = trace.partition("State 2: <GrantEast ")[2]
            require(status == 12 and "Invariant EastGrantWorks is violated." in trace
                    and "issued = TRUE" in after and "green = {}" in after,
                    "Expected a grant with both lamps still red at state 2.", trace)
            require(code == 1 and output.count("error:") == 1
                    and "error: type mismatch" in output and "Step.grantEast" in output,
                    "Expected Lean to reject the all-red grant result.", output)
        else:
            require(status == 0 and re.search(r"\b2 distinct states found, 0 states left", trace),
                    f"Expected two reachable states for {config}.", trace)
            require(code == 0 and "warning:" not in output, f"Lean rejected {config}.", output)
            check_axioms(output, theorem)

    print("  Foundations. Both red passed the conflict checks. TLC and Lean rejected the "
          "failed east grant and accepted the repair.")


def check_proof(lean, evidence, proof, old, new, broken_case):
    proof_path = LEAN / f"{proof}.lean"
    status, output = run([lean, str(proof_path)], evidence / "fixed.lean.log")
    require(status == 0 and "warning:" not in output, "The fixed Lean proof failed.", output)
    check_axioms(output)
    print("  Lean accepted the fixed proof and its axiom dependencies.")

    check_broken_proof(lean, evidence, proof, old, new, broken_case)


def check_broken_proof(lean, evidence, proof, old, new, broken_case, name="Broken"):
    source = (LEAN / f"{proof}.lean").read_text(encoding="utf-8")
    require(source.count(old) == 1, f"Expected exactly one mutation target in {proof}.lean.")
    mutant = evidence / f"{name}.lean"
    mutant.write_text(source.replace(old, new), encoding="utf-8")
    status, output = run([lean, str(mutant)], evidence / f"{name.lower()}.lean.log")
    require(
        status != 0 and ("unsolved goals" in output or "type mismatch" in output)
        and broken_case in output,
        f"Expected Lean to reject the {broken_case} proof case.", output,
    )
    print(f"  Lean rejected the broken {broken_case} rule.")


def check_config(tlc, evidence, model, config, expected, *markers, directory=None, name=None):
    name = name or config
    status, output = run(
        tlc + ["-metadir", str(evidence / name), "-config", f"{config}.cfg", f"{model}.tla"],
        evidence / f"{name}.tlc.log", cwd=directory or TLA,
    )
    require(status == expected and all(marker in output for marker in markers),
            f"Unexpected result for {name} using {config}.cfg.", output)


def rotation_lines():
    """Keep the lesson's one-directive-per-line configuration explicit."""
    required = {"SPECIFICATION Running", "CONSTANT Alternate = TRUE", "INVARIANT Safe",
                "PROPERTY ServeEast", "PROPERTY ServeSouth"}
    lines = []
    for line in (TLA / "Rotate.cfg").read_text(encoding="utf-8").splitlines():
        directive = " ".join(line.partition(r"\*")[0].replace("=", " = ").split())
        if directive:
            lines.append(directive)
    missing = required.difference(lines)
    require(not missing, "Rotate.cfg is missing " + ", ".join(sorted(missing)))
    require(len(lines) == len(required), "Rotate.cfg has extra or repeated directives.")
    return lines


def check_starvation(tlc, evidence, lines):
    """Hold the broken controller fixed and change only the question we ask TLC."""
    source = (TLA / "Service.tla").read_text(encoding="utf-8")
    update = 'IF d = "South" THEN "East" ELSE "South"'
    require(source.count(update) == 1, "Expected one turn update in Service.tla.")
    shutil.copyfile(TLA / "Rotate.cfg", evidence / "Rotate.cfg")
    for waiting, winner in (("East", "South"), ("South", "East")):
        name = f"Starve{waiting}"
        broken = source.replace("MODULE Service", f"MODULE {name}").replace(update, f'"{winner}"')
        (evidence / f"{name}.tla").write_text(broken, encoding="utf-8")
        check_config(tlc, evidence, name, "Rotate", 13, "Temporal properties were violated",
                     "Back to state", directory=evidence, name=name)

        omit = f"Omit{waiting}"
        remaining = [line for line in lines if line != f"PROPERTY Serve{waiting}"]
        (evidence / f"{omit}.cfg").write_text("\n".join(remaining) + "\n", encoding="utf-8")
        check_config(tlc, evidence, name, omit, 0, "No error has been found",
                     "Finished checking temporal properties", directory=evidence)


def check_service(tlc, lean, evidence):
    lines = rotation_lines()
    four_states = "4 distinct states found, 0 states left on queue"
    check_config(tlc, evidence, "Service", "Safety", 0, "No error has been found", four_states)
    check_config(tlc, evidence, "Service", "Rotate", 0, "No error has been found",
                 four_states, "Finished checking temporal properties")
    for config, witness in (("PickAny", "Back to state"), ("Stopped", "Stuttering")):
        check_config(tlc, evidence, "Service", config, 13,
                     "Temporal properties were violated", witness)
    check_starvation(tlc, evidence, lines)
    print("Lesson 5. Removing each road's service check hid its starvation loop.")
    print("  TLC found starvation and stuttering. Rotation with progress passed.")
    check_proof(lean, evidence, "Service", "| .south => .east", "| .south => .south", "south")


def check_replay(tlc, evidence):
    for name in ("StaleDeparture.tla", "Replay.tla", "Replay.cfg"):
        shutil.copyfile(TLA / name, evidence / name)
    for name, flags in (("Valid", []), ("Faulty", ["--movement-only"])):
        status, rows = run([sys.executable, "-B", "-m", "examples.replay", *flags],
                           evidence / f"{name}.tla")
        require(status == 0, "Trace recording failed.", rows)
        status, output = run(
            tlc + ["-metadir", str(evidence / name), "-config", "Replay.cfg", f"{name}.tla"],
            evidence / f"{name}.tlc.log", cwd=evidence,
        )
        if name == "Valid":
            require(status == 0 and "11 distinct states found, 0 states left" in output,
                    "TLC did not match every recorded observation.", output)
        else:
            require(status == 12 and "Invariant Matches is violated" in output
                    and re.findall(r"^State (\d+):", output, re.M)[-1:] == ["7"]
                    and '<<"Receive", 1, "AllRed", 0, 2>>' in rows,
                    "Expected the first mismatch on the stale departure at row 7.", output)
    print("Lesson 6. TLC matched 11 controller observations and rejected the faulty row 7.")


def check_runtime(evidence, pattern):
    status, output = run(
        [sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests", "-p", pattern, "-v"],
        evidence / "runtime.log",
    )
    require(status == 0 and "Ran 0 tests" not in output, f"Regression failed for {pattern}.", output)


def check_seat(tlc, lean, evidence):
    check_config(tlc, evidence, "LastSeat", "SeatWeak", 0,
                 "12 distinct states found, 0 states left on queue")
    check_config(tlc, evidence, "LastSeat", "SeatBlind", 12,
                 "Invariant OneConfirmation is violated.", "State 5: <Claim",
                 'confirmed = {"A", "B"}')
    check_config(tlc, evidence, "LastSeat", "SeatAtomic", 0,
                 "10 distinct states found, 0 states left on queue")
    print("Lesson 7. The seat field hid two confirmations. The atomic claim passed.")
    check_proof(lean, evidence, "LastSeat", "if owner.isSome", "if false", "second_buyer")


def check_booking(tlc, lean, evidence):
    check_config(tlc, evidence, "Booking", "BookingFixed", 0,
                 "25 distinct states found, 0 states left on queue")
    check_config(tlc, evidence, "Booking", "BookingDuplicate", 12,
                 "Invariant AtMostOnce is violated.", "State 4: <Retry")
    check_config(tlc, evidence, "Booking", "BookingStale", 12,
                 "Invariant KeepCurrent is violated.", "State 6: <Cancel")
    print("Lesson 8. TLC caught a duplicate issue and a stale cancellation.")
    check_proof(lean, evidence, "Booking", "then 1 else count", "then 1 else count + 1", "retry_once")
    check_broken_proof(lean, evidence, "Booking", "active = some key",
                       "active.isSome", "old_cancel", "StaleCancel")
    check_runtime(evidence, "test_booking.py")


def challenge_occupancy(tlc, evidence):
    """Keep the faulty transition fixed and change only the observed fact."""
    source = (TLA / "StaleDeparture.tla").read_text()
    (evidence / "StaleDeparture.tla").write_text(challenge.weaken(source))
    shutil.copyfile(TLA / "StaleDepartureBroken.cfg", evidence / "StaleDepartureBroken.cfg")
    status, output = run(
        tlc + ["-metadir", str(evidence / "RecordedOnly"),
               "-config", "StaleDepartureBroken.cfg", "StaleDeparture.tla"],
        evidence / "RecordedOnly.tlc.log", cwd=evidence)
    require(status == 0, "Expected the weakened rule to miss the fault.", output)
    challenge.check_exploration(output, 20)
    print("  Checking only the record hid the same fault across 20 reachable states.")


def check_lesson(number, java, lean, jar, evidence):
    tlc = [java, "-Xmx512m", "-XX:+UseParallelGC", "-cp", str(jar), "tlc2.TLC", "-workers", "1"]

    if number == 5:
        check_service(tlc, lean, evidence)
        return check_runtime(evidence, "test_service.py")

    if number == 6:
        check_runtime(evidence, "test_replay.py")
        return check_replay(tlc, evidence)

    if number == 7:
        return check_seat(tlc, lean, evidence)

    if number == 8:
        return check_booking(tlc, lean, evidence)

    model, config, invariant, proof, old, new, broken_case = LESSONS[number]
    if number == 4:
        tlc += ["-coverage", "1"]
    for broken in (False, True):
        variant = config + ("Broken" if broken else "")
        status, output = run(
            tlc + ["-metadir", str(evidence / variant), "-config", f"{variant}.cfg", f"{model}.tla"],
            evidence / f"{variant}.tlc.log", cwd=TLA,
        )
        if broken:
            violation = f"Invariant {invariant} is violated."
            require(status == 12 and violation in output, f"Expected {violation}", output)
            states = re.findall(r"^State (\d+):", output, re.MULTILINE)
            require(states, "TLC did not print the counterexample.", output)
            print(f"  TLC rejected {variant} at state {states[-1]}.")
        else:
            reachable = re.search(r"(\d+) distinct states found, 0 states left on queue", output)
            require(status == 0 and reachable, f"TLC did not finish checking {variant}.", output)
            print(f"Lesson {number}. TLC checked {reachable[1]} reachable states.")

        if number == 4:
            if broken:
                challenge.check_fault(output)
            else:
                challenge.check_exploration(output, 17)

    if number == 4:
        challenge_occupancy(tlc, evidence)

    if number == 1:
        check_exercise(number, lean, evidence)
        check_grant_effect(lean, tlc, evidence)

    check_proof(lean, evidence, proof, old, new, broken_case)
    if number == 4:
        check_runtime(evidence, "test_stale_departure.py")
        print("  The runtime regression kept the conflicting green closed after a stale departure.")


CHECKED_LESSONS = range(9)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lesson", type=int, choices=CHECKED_LESSONS)
    parser.add_argument("--evidence", type=Path, help="store check output in a new directory")
    args = parser.parse_args()
    numbers = [args.lesson] if args.lesson is not None else CHECKED_LESSONS
    lean = shutil.which("lean")
    require(lean, "Put Lean 4 on PATH.")
    if args.lesson != 0:
        jar_value = os.environ.get("TLA2TOOLS_JAR")
        java = shutil.which("java")
        require(jar_value and Path(jar_value).is_file(), "Set TLA2TOOLS_JAR to an existing jar file.")
        require(java, "Put Java on PATH.")
        jar = Path(jar_value).resolve()

    with tempfile.TemporaryDirectory(prefix="intersection-verification-") as scratch:
        evidence = args.evidence.resolve() if args.evidence else Path(scratch)
        if args.evidence:
            evidence.mkdir(parents=True, exist_ok=False)
        for number in numbers:
            lesson_dir = evidence / f"lesson-{number}"
            lesson_dir.mkdir()
            if number != 0:
                check_lesson(number, java, lean, jar, lesson_dir)
            else:
                check_exercise(number, lean, lesson_dir)

    if args.evidence:
        print(f"Evidence saved at {evidence}.")


if __name__ == "__main__":
    main()
