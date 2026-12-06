# 1. One-way street × one-way street

Two movements cross at `+`. Eastbound traffic enters from the west. Southbound traffic enters from the north. The first model tracks which directions have permission to enter.

```text
                N
                │
                ↓ South
W ─── East ───► + ─── E
                │
                S
```

## Give one movement permission

The controller starts with both signals red. A grant turns one light green. Returning to all red makes either grant available again.

Read the south grant as a guard and an update. The unprimed value describes the current green set. The primed value belongs to the next state. In the fixed configuration, the guard requires an empty set.

```tla
GrantSouth ==
    /\ ("South" \notin green)
    /\ (Overlap \/ green = {})
    /\ green' = green \cup {"South"}
```

```mermaid
stateDiagram-v2
    [*] --> AllRed
    AllRed --> EastGreen: GrantEast
    EastGreen --> AllRed: Clear
    AllRed --> SouthGreen: GrantSouth
    SouthGreen --> AllRed: Clear
```

```mermaid
sequenceDiagram
    participant C as Controller
    participant E as East signal
    participant S as South signal
    C->>E: Grant eastbound
    Note over S: South stays red
    C->>E: Clear
    C->>S: Grant southbound
    Note over E: East stays red
```

## Find the overlap

Predict which two grants will be enough to break the rule if each grant checks only its own lamp. Write down all three states before reading the trace.

In TLA+, `green` is a set. `Init` starts it empty, `GrantEast` and `GrantSouth` add a movement, and `Clear` empties it. `NoConflictingGreen` says the set never contains both directions. Turn on `Overlap` in the supplied broken configuration. TLC finds this shortest trace.

| State | Event | Green |
| --- | --- | --- |
| 1 | Initialize | — |
| 2 | `GrantEast` | East |
| 3 | `GrantSouth` | East, South |

## Prove the grant rules preserve safety

The Lean version represents the same set with two Boolean fields. `Step.grantEast` and `Step.grantSouth` start with both fields false. `Step.clear` sends both fields back to false.

Lean expresses the invariant as a proposition. The symbol `∨` means “or.”

```lean
def Safe (s : Lamps) : Prop := s.east = false ∨ s.south = false

theorem step_safe {s t : Lamps} (step : Step s t) : Safe t := by
  cases step <;> simp [Safe]
```

`step_safe` checks each possible resulting state. `no_conflicting_green` covers the initial state and any last step that reaches a later state.

```mermaid
flowchart LR
    A[Both lamps start red] --> C[Every reachable state has a red lamp]
    B[Grant east, grant south, and clear each leave a red lamp] --> C
```

```sh
python3 scripts/check.py --lesson 1
```

The Lean negative control grants south while east is already green. The `grantSouth` case reduces to a requirement that one of two green lamps is red. Restore the shared all-red guard and rerun the lab. For an implementation regression test, issue both grants together and check the observable signals after both requests settle. Before moving on, ask what happens if a vehicle is still inside after `Clear`. Lesson 2 adds the state needed to answer that question.

[TLA+](../models/tla/OneWay.tla) · [Fixed configuration](../models/tla/OneWay.cfg) · [Broken configuration](../models/tla/OneWayBroken.cfg) · [Lean 4](../models/lean/OneWay.lean) · [Lesson 2](02-mixed.md)

[See the full reachable-state graph](../diagrams/reachable-states.md#1-one-way-streets).
