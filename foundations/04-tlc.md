# F4 · Follow TLC through the intersection

Imagine a pile of cards waiting to be checked. Start with A. Each time
you pick a card, check the invariant and follow every enabled action.
Put newly discovered cards in the pile. Keep a record of the arrow
that first led to each one so you can explain a failure.

This is a paper version of a **model check**. TLC can explore the
reachable states of this finite model, even though a driver could see
the cycle repeat forever.

| Card examined | Newly discovered cards | Still to examine |
| --- | --- | --- |
| A · Both red | B and C | B, C |
| B · East green | None. Clear leads back to A. | C |
| C · South green | None. Clear leads back to A. | Empty |

TLC reports `3 distinct states found, 0 states left on queue` for the
[fixed configuration](../models/tla/OneWay.cfg). A repeated visit to A
does not create a fourth state.

## Read a failure from the bottom up

Allow overlapping grants with [OneWayBroken.cfg](../models/tla/OneWayBroken.cfg).
Here is one **counterexample**, a sequence that refutes the rule.
The action labels name the step that produced the state below them.
Source locations are omitted.

```text
Error: Invariant NoConflictingGreen is violated.
State 1: <Initial predicate>
green = {}
State 2: <GrantEast>
green = {"East"}
State 3: <GrantSouth>
green = {"East", "South"}
```

Cover the first two states. Which rule does state 3 violate? Uncover
state 2. Which guard could have stopped the last arrow? Finally, check
that the starting state is plausible.

<details>
<summary>Diagnose the last arrow</summary>

State 3 contains both directions. State 2 is legal. `GrantSouth` saw
south red and allowed the grant despite east already being green.
Requiring an empty set blocks that arrow. The other direction needs the
same guard. Reversing the order would otherwise reproduce the problem.

</details>

## A search can finish while a driver waits

```mermaid
flowchart LR
    A["A · Both red"] -->|Grant south| C["C · South green"]
    C -->|Clear| A
    A -.->|Available but never chosen| B["B · East green"]
```

- **Safety.** “The two lights never show green together.” One visit to
  D is enough to show a violation. No later action can erase that visit.
- **Liveness.** “A pending east request eventually gets a turn.” Waiting
  through ten cycles leaves open the possibility of service on the next
  one. A loop that can keep a request waiting forever is the concern.

Our model remembers no requests and imposes no scheduling rule. The
picture illustrates one possible schedule. In `OneWay.cfg` we ask TLC
to check only the conflict rule. To check eventual service, first model
pending requests and decide when a request must be served. A **fairness
assumption** restricts which schedules count. It needs a reason grounded
in the actual controller.

**Try it.** Would “respond within three ticks” need an infinite trace
to disprove?

<details>
<summary>Compare a deadline with eventual service</summary>

No. If the model includes a clock and a pending request, you can point
to a missed deadline after a finite wait. That makes the deadline a
safety property. The current lamp model contains no clock.

</details>

Read more in Hillel Wayne's [Temporal Properties](https://learntla.com/core/temporal-logic.html).

[Previous — TLA+](03-tla.md) · [Foundations](README.md) · [Next — read a Lean goal](05-lean.md)
