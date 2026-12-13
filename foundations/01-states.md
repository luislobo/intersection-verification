# F1 · Draw the controller before writing it

Try a one-line fix. Make South check East, too. Then press the buttons
in the opposite order. Is there still a way to reach two greens?

Draw the moves somewhere Reset can’t erase them.

Give yourself four cards. On each, draw east on the left and south on
the right. A card is a **state**, a snapshot of everything this little
controller remembers.

| Card | East | South |
| --- | --- | --- |
| A | Red | Red |
| B | Green | Red |
| C | Red | Green |
| D | Green | Green |

Start at A. This time we will give the handlers a shared rule.

| Event | When it is allowed (guard) | Result (update) |
| --- | --- | --- |
| Grant east | Both red | Only east green |
| Grant south | Both red | Only south green |
| Clear | A lamp is green | Both red |

A **transition** connects a before card to an after card. A **guard**
answers “may this happen now?” An **update** tells you which card to
pick next. A south request can arrive while east is green. The grant
itself is disabled. Our model does not yet record pending requests.

Slide D under a mug. Start at A and draw every allowed arrow. Repeat
from each new card you reach. Will you ever have to lift the mug?

<details>
<summary>Compare your graph</summary>

```mermaid
stateDiagram-v2
    state "A · Both red" as A
    state "B · East green" as B
    state "C · South green" as C
    [*] --> A
    A --> B: Grant east
    B --> A: Clear
    A --> C: Grant south
    C --> A: Clear
```

D is a perfectly good card. It is **unreachable** from A under these
rules. The diagram shows only reachable states and lamp changes. The
controller can also stay where it is.

</details>

## How long do we have to keep playing?

Try ten moves. Then imagine ten million. What would guarantee
the next move can’t break the rule?

A **trace** is one walk through the graph. The walk A → B → A → C
contains four observations but only three distinct states. You can
repeat it with a clear between cycles for as long as you like.

An **invariant** holds in every reachable state. To argue that at least
one lamp is always red, check the start and the arrows.

1. At A, both lamps are red.
2. A grant leaves the other lamp red. A clear leaves both red. Waiting
   changes neither lamp.

This pattern is called **induction**. If we start with the rule and
every allowed step preserves it, no finite sequence can break it.

**Break it.** Give the south handler its old guard back. It may add
south whenever south is red. Which single new arrow breaks the argument?

<details>
<summary>Find the first bad transition</summary>

B → D. A → B still works as intended. South now checks its own lamp
and fails to notice east. Recover by requiring both red before a grant.

</details>

[Previous — why verify?](00-why.md) · [Foundations](README.md) · [Next — the math behind the cards](02-logic.md)
