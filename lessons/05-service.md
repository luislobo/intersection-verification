# 5. A green light that never comes

The first bus goes by. The lights clear. A second bus goes by. From
the yellow car you can see the driver of the third bus waving you
through, but your light is still red.

Mara checks the dashboard. “The controller’s busy. It’s changed the
lights six times.”

How many more changes would convince you that you’ll get a turn?
Could you keep that dashboard happy all day while the yellow car waits?

Assume both roads always have demand. Ignore timers and individual
vehicles. The promise for this lesson is **each road gets green again
and again**. This is a liveness property.

## Try a schedule

![South has green. The yellow car on East is waiting at red.](../diagrams/scenes/south.jpg)

One snapshot looks safe. How many times could this same snapshot recur before East gets a turn?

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

## Two fixes that sound convincing

“Make it keep moving,” you suggest. Mara sends another bus through.
“Fine. Make the roads take turns.” She stops pressing buttons.

Write a rule for each of those tricks. Then see which combination
survives both. You’ll find the results under four different names.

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

## Can a broken controller pass?

South gets the first green. A bug then sets every next turn to East.
Draw the next four changes. Does South get another green? Would a
check that both roads get green *at least once* catch the bug?

The lesson runner generated this broken controller as `StarveSouth.tla`.
Use the same shell as before. Read the first trace and circle the states
that repeat. Then compare the two configurations and predict the second
result before opening it.

```sh
run="$lab/run/lesson-5"
cat "$run/StarveSouth.tlc.log"
cat "$run/Rotate.cfg" "$run/OmitSouth.cfg"
cat "$run/OmitSouth.tlc.log"
```

<details>
<summary>Why did the same controller get two verdicts?</summary>

| State | Green | Next turn |
| --- | --- | --- |
| 1 | Neither | South |
| 2 | South | East |
| 3 | Neither | East |
| 4 | East | East |
| Back to 3 | Neither | East |

With both promises in `Rotate.cfg`, TLC finds the loop from 3 to 4
and back. South gets green once, before the loop. A passenger arriving
at state 3 could wait forever.

`OmitSouth.cfg` drops just `PROPERTY ServeSouth`. The lamps never
conflict and East keeps getting green. TLC reports `No error has been
found`. Both runs visit four states. Even a message saying TLC finished
checking temporal properties only tells you it checked the promises
it was given.

</details>

**Try the other road.** Run the same experiment with East waiting.
Predict whether South's first green will be part of the loop this time.

```sh
cat "$run/StarveEast.tlc.log"
cat "$run/OmitEast.cfg" "$run/OmitEast.tlc.log"
```

`StarveEast` keeps handing the turn to South, so the loop returns to
state 1. The course checker requires both promises in the real
[Rotate.cfg](../models/tla/Rotate.cfg). It also runs both broken
controllers and checks that removing the matching promise hides each
failure. Only the generated copies omit a promise.

**In your own project**, pick a requirement. What small change would
break just that requirement? Run the check against that change. If
it still passes, inspect which promises the checker actually loaded.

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
