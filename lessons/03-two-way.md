# 3. Two-way street × two-way street

You’ve taught the controller to wait until the crossing is empty.
Mara takes every car off the board. “Great. Can I break it without
putting a single one back?”

Both streets now carry traffic in both directions. A driver approaching
from the west wants to turn left and head north. Trace that curve
with one finger. With the other, drive straight from east to west.
Where do your fingers meet?

![The protected left follows a curved route from west to north. All straight movements have STOP signals.](../diagrams/scenes/turn.jpg)

## Build a phase plan from compatible movements

The matrix states the model's compatibility rules for distinct movements. The two opposite straight pairs are compatible. The protected left turn runs alone. The turn's conflicts are conservative teaching assumptions.

Keep the same transitions. Extend the routes that a group can serve, then add Turn to the rotation. The configuration selects which plan TLC explores.

```tla
Routes(g) ==
    CASE g = "EW" -> {"East", "West"}
      [] g = "NS" -> IF TwoWayNorthSouth THEN {"North", "South"} ELSE {"South"}
      [] OTHER    -> IF TwoWayNorthSouth
                     THEN (IF Fault = "turn" THEN {"Left", "West"} ELSE {"Left"})
                     ELSE {}
```

| Movement | East | West | North | South | Left |
| --- | --- | --- | --- | --- | --- |
| East | — | Compatible | Conflict | Conflict | Conflict |
| West | Compatible | — | Conflict | Conflict | Conflict |
| North | Conflict | Conflict | — | Compatible | Conflict |
| South | Conflict | Conflict | Compatible | — | Conflict |
| Left | Conflict | Conflict | Conflict | Conflict | — |

```mermaid
stateDiagram-v2
    [*] --> EWGreen
    EWGreen --> DrainEW: Close
    DrainEW --> NSGreen: Advance [inside empty]
    NSGreen --> DrainNS: Close
    DrainNS --> LeftGreen: Advance [inside empty]
    LeftGreen --> DrainLeft: Close
    DrainLeft --> EWGreen: Advance [inside empty]
```

```mermaid
sequenceDiagram
    participant N as Northbound vehicle
    participant C as Controller
    participant L as Left-turn signal
    participant T as Turning vehicle
    participant W as Westbound signal
    Note over C: North and south phase closes
    N->>C: Last northbound occupant leaves
    C->>L: Advance opens protected left
    Note over W: Westbound stays red
    T->>C: Enter on protected green
    C->>L: Close
    Note over C: Wait for the turning vehicle to clear
    T->>C: Leave
    C->>W: Advance opens east and west
```

## Find the bad group

Predict which invariant can fail even if nobody enters the crossing. Circle the first phase whose list of allowed movements makes the failure possible.

<details>
<summary>Open the empty-crossing trace</summary>

The TLA+ `TwoWay` configuration adds northbound to `Routes("NS")` and adds `Turn` to the cycle. The `Fault = "turn"` configuration puts westbound in the turn group. Even with an empty crossing at every handoff, TLC finds that the group can expose incompatible greens.

| State | Event | Green | Inside |
| --- | --- | --- | --- |
| 1 | Initialize | East, West | — |
| 2 | `Close` | — | — |
| 3 | `Advance` | North, South | — |
| 4 | `Close` | — | — |
| 5 | `Advance` | Left, West | — |

Every cell in the last column is empty. Waiting longer between phases
won’t fix a pair of greens that come on together. Which entry would
you erase from the last row?

</details>

## Recheck the phase plan in Lean

The occupancy argument from lesson 2 still applies. `routes_compatible` is where the route geometry enters the proof.

The two public theorems specialize one argument to the two plans. Review the `routes` and `Compatible` definitions when adding a movement.

```lean
theorem mixed_safe {s : State} (path : Reachable false s) : Safe false s :=
  no_conflicting_traffic path

theorem two_way_safe {s : State} (path : Reachable true s) : Safe true s :=
  no_conflicting_traffic path
```

When the negative control adds westbound to the turn group, Lean cannot prove the required compatibility for Left and West.

```mermaid
flowchart LR
    A[All active movements belong to the current group] --> C[No conflicting traffic]
    B[New plan groups: East and West, North and South, Left alone] --> D[Every group is internally compatible]
    D --> C
```

```sh
python3 scripts/check.py --lesson 3
```

Restore the protected group to Left alone and rerun the lab. For an implementation regression test, sample the visible signals as the controller enters the left-turn phase. Verify that Left is green while West stays red. In the capstone, you will add a new failure that tests both the model and the assumptions behind it.

[Lesson 2](02-mixed.md) · [TLA+](../models/tla/Clearance.tla) · [Fixed configuration](../models/tla/TwoWay.cfg) · [Broken configuration](../models/tla/TwoWayBroken.cfg) · [Lean 4](../models/lean/Clearance.lean) · [Capstone](04-capstone.md)

[See the full reachable-state graph](../diagrams/reachable-states.md#3-two-way-streets-and-a-protected-turn).
