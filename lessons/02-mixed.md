# 2. Two-way street × one-way street

“All red,” you say. “South can go.”

Mara freezes the simulator. “Look again.”

Cover the center of the picture and read just the lamps. Make your
decision. Now move your hand. Would you still wave southbound traffic through?

![All three lamps are red. An eastbound car is still in the crossing, in the lower of two horizontal lanes.](../diagrams/scenes/clearance.jpg)

## The car didn’t disappear

The horizontal street now has separate lanes for East and West. Both
can go straight together. South crosses both paths. That little yellow
car changes the question we have to ask before opening South.

Try this with a coin. Slide it into the crossing. Turn every light
red. Leave the coin exactly where it is. Which field in our first
model could tell you it’s there?

`inside` records the movements with a vehicle still in the crossing. `Close` turns all signals red and keeps the current group. Vehicles can leave while all signals are red. `Advance` opens the next group when `inside` is empty.

The old group tells you which phase admitted any remaining occupants. Advance changes the group and opens the new green in one step.

```tla
Advance ==
    /\ draining
    /\ (inside = {} \/ Fault = "early")
    /\ group' = Following(group)
    /\ draining' = FALSE
    /\ UNCHANGED inside
```

```mermaid
stateDiagram-v2
    [*] --> EWGreen
    EWGreen --> DrainEW: Close
    DrainEW --> SouthGreen: Advance [inside empty]
    SouthGreen --> DrainSouth: Close
    DrainSouth --> EWGreen: Advance [inside empty]
```

The diagram shows controller modes. `Enter` changes occupancy within a green mode, and `Leave` changes occupancy within either a green or an all-red mode.

```mermaid
sequenceDiagram
    participant E as Eastbound vehicle
    participant C as Controller
    participant S as South signal
    E->>C: Enter on eastbound green
    Note over C,S: Close sets all signals red
    Note over C: Advance waits while eastbound is inside
    E->>C: Leave
    C->>S: Advance opens southbound green
```

## Find the early opening

Predict the shortest sequence that leaves a vehicle inside when the next phase starts. Write down `Green` and `inside` after both `Close` and `Advance`.

<details>
<summary>Compare the coin with the trace TLC found</summary>

`Clearance.tla` separates the signal group from occupancy. `NoConflictingTraffic` checks every pair in `Green ∪ inside`. With `Fault = "early"`, `Advance` can open southbound while an eastbound or westbound vehicle still occupies the crossing. TLC found the following trace. Either horizontal movement can play the same role.

| State | Event | Green | Inside |
| --- | --- | --- | --- |
| 1 | Initialize | East, West | — |
| 2 | `Enter` | East, West | East |
| 3 | `Close` | — | East |
| 4 | `Advance` | South | East |

The violation occurs as soon as the controller grants a conflicting movement, before any southbound vehicle enters.

Try the same four moves with the repair. The coin is still there.
Which button should refuse to work? Slide the coin out and try again.

</details>

## Prove that active movements belong to one group

`Step` in Lean mirrors `Enter`, `Leave`, `Close`, and `Advance`. The list `inside` represents the TLA+ set. Entry requires the movement to be absent, so the reachable list has at most one copy of each movement. Membership captures the occupancy relation in both versions.

Lean writes the same guard into the constructor. This step starts in a draining state with `[]` (empty occupancy). It ends with the next group green and the crossing still empty.

```lean
| advance {g : Group} : Step twoWayNS ⟨g, true, []⟩ ⟨following twoWayNS g, false, []⟩
```

`step_preserves_inside` shows that occupants belong to the current group. Induction extends this result to every reachable state. Any green movement also belongs to that group. `routes_compatible` checks which pairs the group can allow, so `mixed_safe` follows.

```mermaid
flowchart LR
    A[Each step preserves group membership] --> B[All reachable occupants belong to the current group]
    B --> C[Green movements and occupants share one group]
    D[Routes in each group are compatible] --> E[No conflicting traffic]
    C --> E
```

```sh
python3 scripts/check.py --lesson 2
```

The Lean negative control lets `advance` carry occupants into the next group. The previous proof gives membership in the old group, so Lean cannot establish membership in the new group. Restore the empty-crossing guard. For an implementation regression test, hold an eastbound vehicle inside after red and assert that the southbound signal stays red until the vehicle exits.

[Lesson 1](01-one-way.md) · [TLA+](../models/tla/Clearance.tla) · [Fixed configuration](../models/tla/Mixed.cfg) · [Broken configuration](../models/tla/MixedBroken.cfg) · [Lean 4](../models/lean/Clearance.lean) · [Lesson 3](03-two-way.md)

[See the full reachable-state graph](../diagrams/reachable-states.md#2-mixed-street-directions).
