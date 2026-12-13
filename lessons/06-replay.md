# 6. Which observation first disagrees with the model?

A green light opens while vehicle 2 is inside. The incident report
blames `Advance`. You have a record of the controller's decisions.
Can you show where it first went wrong?

This exercise adapts [Markus Kuppe's BlockingQueue tutorial](https://github.com/lemmy/BlockingQueue)
and the [TLA+ trace validation guide](https://www.docs.tlapl.us/using:tlc:trace_validation).
We record a single deterministic scenario and replay it against
[the lesson 4 specification](../models/tla/StaleDeparture.tla).

```mermaid
sequenceDiagram
    participant D as Driver of the test
    participant C as Python controller
    participant R as Trace recorder
    participant T as TLC
    D->>C: Deliver departure 1 while vehicle 2 is inside
    C-->>R: Phase and recorded occupant
    D-->>R: Event, vehicle ID and physical occupant
    R->>T: Ordered observations
    T->>T: Apply the specified action and compare fields
```

## Investigate

Run from the repository root after [setup](../README.md#run-the-exercises).

```sh
lab=$(mktemp -d)
python3 scripts/check.py --lesson 6 --evidence "$lab/run"
cd "$lab/run/lesson-6"
cat Valid.tla Faulty.tla
cat Faulty.tlc.log
```

Row 1 is the initial observation. Each tuple gives the event, its
vehicle ID, the phase, the controller's recorded occupant and the
physical occupant. Zero means no ID. Cover the final row and compare
the two traces. Where does the first mismatch appear?

[Replay.tla](../models/tla/Replay.tla) imports the original actions.
A trace event selects the action. The **model** calculates the expected
next state. `Matches` compares the model's fields with the observation.
A rejected advance is recorded as `Blocked` and must have a disabled
`Advance` action. Increasing the row number keeps even an unchanged
observation visible to TLC.

<details>
<summary>Compare the evidence</summary>

![Row 7 of the faulty trace. The controller records an empty crossing while car 2 is still inside.](../diagrams/scenes/stale.jpg)

| Row | Event | Correct record | Faulty record | Physical occupant |
| --- | --- | --- | --- | --- |
| 6 | Close | 2 | 2 | 2 |
| 7 | Receive departure 1 | 2 | Empty | 2 |
| 8 | Attempt advance | 2, blocked | Empty, advanced | 2 |

The [faulty handler](../examples/replay.py) clears the slot on any
departure. TLC stops at row 7. The log shows the **expected** model
value `recorded = 2`. The seventh tuple in `Faulty.tla` shows the
observed zero. Repair the ID comparison first. The correct trace
continues through a matching departure and successful advance at row 11.
The [Lean proof](../models/lean/StaleDeparture.lean) explains why a
mismatched ID preserves the slot for arbitrary natural-number IDs.

</details>

## What did we actually check?

The [Python controller](../examples/stale_departure.py) supplies its
phase and recorded occupant. The harness supplies physical movements
and ordered inputs. It records two IDs and one stale message. The
checker requires all 11 valid observations, so silently replaying a
short prefix cannot pass. This checks one execution and its deliberate
fault. Other schedules, lost sensor events and logs from a deployed
system remain outside the experiment.

**Try a second fault.** In a copy of the evidence, change only the
phase on row 6 of `Valid.tla` to `"EastGreen"`. Run
`java -cp "$TLA2TOOLS_JAR" tlc2.TLC -config Replay.cfg Valid.tla`
from that copy. Predict the first failed row before reading the output.

[Service](05-service.md) · [References](../REFERENCES.md) · [Course](../README.md) · [Next — the last seat](07-last-seat.md)
