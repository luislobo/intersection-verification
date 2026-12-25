"""Distinguish a successful search from an unsafe trace and a misleading pass."""
import re


def weaken(source):
    clause = "=> physical = Empty"
    if source.count(clause) != 1:
        raise ValueError("expected one physical occupancy invariant")
    return source.replace(clause, "=> recorded = Empty")


def check_exploration(output, expected):
    totals = re.findall(r"^\d+ states generated, (\d+) distinct states found, (\d+) states left on queue\.$",
                        output, re.M)
    covered = re.search(r"^<NoConflictingGreenWithOccupant line [^\n]+>\n +line [^\n]+: [1-9]", output, re.M)
    if (totals != [(str(expected), "0")] or not covered
            or "Model checking completed. No error has been found." not in output):
        raise ValueError(f"expected a complete {expected}-state occupancy check")


def check_fault(output):
    states = re.findall(r"^State (\d+): ([^\n]+)\n((?:/\\ [^\n]+\n)+)", output, re.M)
    if ("Error: Invariant NoConflictingGreenWithOccupant is violated." not in output
            or [int(n) for n, _, _ in states] != list(range(1, 9))):
        raise ValueError("expected the eight-state occupancy violation")
    for step, action, phase, recorded in (
            (6, "Close", "AllRed", 2), (7, "ReceiveDeparture", "AllRed", 0),
            (8, "Advance", "ConflictingGreen", 0)):
        _, transition, fields = states[step - 1]
        expected = {"departure = 1", "physical = 2", "nextId = 3",
                    f'recorded = {recorded}', f'phase = "{phase}"'}
        if not transition.startswith(f"<{action} ") or {s[3:] for s in fields.splitlines()} != expected:
            raise ValueError(f"wrong stale-departure trace at state {step}")
