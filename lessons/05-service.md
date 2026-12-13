# 5. A green light that never comes

A southbound bus goes through. The signals clear. Another bus goes through.
The eastbound driver sees the lights changing but never gets green.
Which line in the no-conflict rule would stop this?

Assume both roads always have demand. Ignore timers and individual
vehicles. The promise for this lesson is **each road gets green again
and again**. This is a liveness property.

## Try a schedule

Open [the crossing](../labs/index.html) locally in a browser. Select
free choice, grant south and clear twice. Read the history. Which state
could the controller return to forever? Select alternating turns and
try the same moves. What change did the controller refuse?

```mermaid
stateDiagram-v2
    [*] --> RedSouth
    state "Both red · south next" as RedSouth
    state "Both red · east next" as RedEast
    RedSouth --> South: Grant south
    South --> RedEast: Clear
    RedEast --> South: Ignore turn
    RedEast --> East: Honor turn
    East --> RedSouth: Clear
```

The diagram overlays the bad choice on the alternating cycle. Free
choice can also start with east. The full model keeps a turn even
when the controller ignores it.

## Run four checks

From the root after [setup](../README.md#run-the-exercises), run

```sh
lab=$(mktemp -d)
python3 scripts/check.py --lesson 5 --evidence "$lab/run"
cat "$lab/run/lesson-5/PickAny.tlc.log"
cat "$lab/run/lesson-5/Stopped.tlc.log"
```

Read [Service.tla](../models/tla/Service.tla). `[]<>` means “always,
eventually.” From every point there must be another opportunity to
see the lamp green. `WF_vars(Next)` says that if a state-changing
step stays enabled, the controller cannot postpone all steps forever.
It does not choose which road wins.

| Configuration | Turn rule | Controller progress | Question |
| --- | --- | --- | --- |
| [Safety](../models/tla/Safety.cfg) | Free | Assumed | Can both lamps be green together? |
| [PickAny](../models/tla/PickAny.cfg) | Free | Assumed | Does each road keep receiving green? |
| [Rotate](../models/tla/Rotate.cfg) | Alternate | Assumed | Does the repair serve both roads? |
| [Stopped](../models/tla/Stopped.cfg) | Alternate | Unspecified | What if the controller stops? |

<details>
<summary>Read the two different failures</summary>

Safety passes. In PickAny, `Back to state` closes a loop. One
direction can win every time even though the controller keeps acting.
Rotate passes with four reachable states. In Stopped, `Stuttering`
means one observation can persist forever. Alternating grants cannot
make a stopped controller run. A finite browser history illustrates
a possible loop. TLC checks the infinite behavior.

</details>

## What Lean can establish here

[Service.lean](../models/lean/Service.lean) proves `following road ≠ road`
by considering both directions. Change the south branch to return south.
The failing branch asks you to show that south differs from itself.
The proof establishes the turn update. TLC checks the scheduling
claim under the stated progress assumption.

**Transfer.** A team promises a green within 30 seconds. What information
is missing? Sketch a clock and a pending request. Decide when the
deadline starts. Neither a turn count nor eventual service gives a
wall-clock bound.

Inspired by Hillel Wayne's [Temporal Properties](https://learntla.com/core/temporal-logic.html).
[References](../REFERENCES.md) · [Course](../README.md) · [Next — trace validation](06-replay.md)
