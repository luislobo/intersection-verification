# 6. Which observation first disagrees with the model?

Car 2 is still in the crossing. South turns green. The last action
in the trace is `Advance`. Is that where the bug is?

Compare the test harness’s view of the road, the controller’s record
and a model of what the controller should do with each message.
Try two investigations. When does the record first lag behind the
road? When does the controller first break a rule? Put a pencil mark
beside each answer. They might land on different lines.

This exercise adapts [Markus Kuppe's BlockingQueue tutorial](https://github.com/lemmy/BlockingQueue)
and the [TLA+ trace validation guide](https://www.docs.tlapl.us/using:tlc:trace_validation).
We record a single deterministic scenario and replay it against
[the lesson 4 specification](../models/tla/StaleDeparture.tla).

```mermaid
sequenceDiagram
    participant D as Test harness
    participant C as Python controller
    participant R as Trace recorder
    participant T as TLC
    D->>C: Deliver departure 1 while vehicle 2 is inside
    C-->>R: Phase and recorded occupant
    D-->>R: Event, vehicle ID and physical occupant
    R->>T: Ordered observations
    T->>T: Apply the specified action and compare fields
```

## Connect the obligation

Map the [capstone](04-capstone.md) rule to the event ID, physical observer,
controller update and next signal. Predict the first bad row before running the
test. Complete the [implementation and peer review](course.md#v-connect-implement-and-verify)
after the replay.

## Investigate

Run from the repository root after [setup](../README.md#run-the-exercises).

```sh
lab=$(mktemp -d)
python3 scripts/check.py --lesson 6 --evidence "$lab/run"
cd "$lab/run/lesson-6"
cat Valid.tla Faulty.tla
```

Row 1 is the initial observation. Each tuple gives the event, its
vehicle ID, the phase, the controller's recorded occupant and the
physical occupant. Zero means no ID.

### Would you file a bug here?

Read just the first four rows of `Valid.tla`. Where do the last two
columns first disagree? If you’re tempted to file a bug, check which
message has actually reached the controller.

<details>
<summary>Why TLC accepts the first disagreement</summary>

At row 3, car 1 leaves. The test harness records an empty lane. The
controller still records car 1 until its departure message arrives at
row 4. Both versions behave this way. The model allows that delay.

If we tried to “fix” this by demanding equal columns at every step,
we’d reject the working controller too.

</details>

### Now find a rule the controller broke

Compare the rows of `Faulty.tla` with the same rows of `Valid.tla`.
Stop at the first difference between the two runs. Predict the value
the controller should have kept. Then run `cat Faulty.tlc.log`.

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

**Write a one-line incident report.** Name the row, the
message and the value that should have survived. Is that enough to reproduce it?

**Try a second fault.** In a copy of the evidence, change only the
phase on row 6 of `Valid.tla` to `"EastGreen"`. Run
`java -cp "$TLA2TOOLS_JAR" tlc2.TLC -config Replay.cfg Valid.tla`
from that copy. Predict the first failed row before reading the output.

[Service](05-service.md) · [References](../REFERENCES.md) · [Course](../README.md) · [Next — the last seat](07-last-seat.md)
