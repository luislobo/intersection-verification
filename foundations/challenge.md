# Which broken button passes?

Draw both lamps red. Press **Grant east** once. The controller announces
that the grant succeeded. Both lamps stay red.

Before checking the answers, fill the two right-hand columns. A check passes
when the statement in the column heading is true.

| After an accepted east grant | At most one green? | East is green? |
| --- | --- | --- |
| East green, south red | | |
| Both green | | |
| Both red | | |

Circle a row where the first rule passes even though the grant was useless.
What observation tells you the button was pressed? Could a photograph of two
red lamps tell you that the grant succeeded?

<details>
<summary>Compare the two checks</summary>

| Result | No conflict | East received the grant |
| --- | --- | --- |
| East only | Pass | Pass |
| Both | Fail | Pass |
| Neither | Pass | Fail |

You need both promises. Record that a grant was issued so you can distinguish
a failed grant from the all-red starting state. A third question, whether a
waiting street eventually gets a turn, needs a sequence of events.

</details>

**Try a different observer.** One car leaves, another enters, then a duplicate
message arrives for the first car. The screen says empty. Someone looking
out the window sees a car. Write down which observation must block the next
green. Keep your prediction for the [capstone](../lessons/04-capstone.md).

[Previous — TLC](04-tlc.md) · [Course](../lessons/course.md) · [Next — read a proof](05-lean.md)
