# F3 · Read a TLA+ specification

Mara draws an arrow from B (east only) to D (both green).
“Old version or new version?” she asks.

Keep B in your left hand and D in your right. When the symbols start
looking like punctuation soup, come back to those hands. The entire
question is whether one move can take you from left to right.

TLA+ is the language we’ll use to describe the moves. TLC is the
program that explores them. For the next few minutes, you’re TLC.

Open [OneWay.tla](../models/tla/OneWay.tla) alongside this page.
It uses the green set from [the four cards](02-logic.md).

## Start with one line

```tla
Init == green = {}
```

The double equals **defines** the name `Init`. The single equals asks
whether two values are equal. This line says which states count as a
start. Only card A has an empty green set.

`green` is a **variable**. It can change from state to state. The
**constant** `Overlap` keeps one value for the whole run.
[OneWay.cfg](../models/tla/OneWay.cfg) sets it to `FALSE`.

## Test a pair of cards

Read the last line first. The little tick in `green'` means “look at
your right hand.” The other `green` is the card in your left.

```tla
GrantSouth ==
    /\ ("South" \notin green)
    /\ (Overlap \/ green = {})
    /\ green' = green \cup {"South"}
```

The first two lines under `GrantSouth` are guards. The third constrains
the next state. Each `/\` means “and,” so all three must hold together.

| Expression | How to read it |
| --- | --- |
| `"South" \notin green` | South is absent from the current set. |
| `Overlap \/ green = {}` | Either the overlap switch is on or the current set is empty. |
| `green'` | The green set in the proposed **next** state. Say “green prime.” |
| `green \cup {"South"}` | Take the current set and add south, keeping its other members. |

Try A → C. South is absent, the current set is empty, and adding south
produces exactly C. The action allows this pair. The lines describe
conditions on one step. There is no intermediate lamp change between them.

**Your turn.** Test B → D with `Overlap = FALSE`. Circle the first
condition that fails. Then flip the constant to `TRUE` and try again.

<details>
<summary>Compare the two evaluations</summary>

| Test for B → D | Switch off | Switch on |
| --- | --- | --- |
| South absent in B | Yes | Yes |
| Switch on or B empty | **No** | Yes |
| D equals B with south added | Yes | Yes |

The second line blocks the faulty step. The update is identical in both runs.

</details>

## From one step to an execution

```tla
Next == GrantEast \/ GrantSouth \/ Clear
Spec == Init /\ [][Next]_green
```

`Next` accepts a pair if any one of the actions allows it. `Spec` starts
at `Init`. The box `[]` means “always.” At each step `[Next]_green`
allows a `Next` action or an unchanged `green` value. An unchanged step
is called **stuttering**. The formula leaves the choice of action open.

```tla
NoConflictingGreen == ~({"East", "South"} \subseteq green)
```

`\subseteq` asks if every member on the left occurs on the right.
`~` negates the answer. On card D both names are present, so the rule
fails. The configuration tells TLC to check this rule as an invariant.

**Check yourself.** If you delete `GrantSouth` from `Next`, could the
no-conflict check still pass? Which driver would notice?

<details>
<summary>See what the invariant leaves out</summary>

Yes. From A there is no longer a path to C. A southbound driver loses
service even though the conflict check still passes.

</details>

Read more in [Leslie Lamport, A High-Level View of TLA+](https://lamport.azurewebsites.net/tla/high-level-view.html).

[Previous — logic](02-logic.md) · [Foundations](README.md) · [Next — follow TLC](04-tlc.md)
