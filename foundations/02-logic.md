# F2 · The math behind four cards

“East,” you say. Mara writes `{"East"}`. You write `⟨true, false⟩`.
You’ve both described the same picture. Then she turns the paper
upside down and asks, “Does the order matter?”

Try swapping the names in `{"East", "South"}`. The same two roads
still have green. That’s a **set**. Order and duplicates don’t matter.
Now swap the two answers in `⟨true, false⟩`. You just gave the other
driver permission. A pair has an order. We always put east first.

You’ll meet the set in TLA+ and the pair in Lean. Keep this table as
a translation guide. Empty braces mean nobody has green.

| Card | Set of green directions | Pair `⟨east, south⟩` | At least one red? |
| --- | --- | --- | --- |
| A | `{}` | `⟨false, false⟩` | Yes |
| B | `{"East"}` | `⟨true, false⟩` | Yes |
| C | `{"South"}` | `⟨false, true⟩` | Yes |
| D | `{"East", "South"}` | `⟨true, true⟩` | No |

A **proposition** is a statement you can ask to be proved, such as
“east is red on card C.” A **predicate** takes an input and gives you a
proposition. For example, `Safe(card)` means “at least one lamp on this
card is red.” Substitute D to get a false statement.

## How many ways can we say the same thing?

You wrote “never both green.” Mara wrote “at least one red.”
Before arguing about wording, use the four cards to look for a
picture where one of you would say yes and the other would say no.

Let E mean “east is green” and S mean “south is green.” Read each row
aloud. With two colors, “east is red” means “east is not green.”

| Symbol | Read it as | Cards where it holds |
| --- | --- | --- |
| `¬E` | East is red | A, C |
| `E ∧ S` | Both are green | D |
| `E ∨ S` | At least one is green, possibly both | B, C, D |
| `¬(E ∧ S)` | The two lamps are not both green | A, B, C |
| `¬E ∨ ¬S` | At least one is red | A, B, C |
| `E → ¬S` | If east is green, south must be red | A, B, C |

The last three rows agree on all four cards. The arrow on the last row
is **implication**. It places a condition on cards where east is green.
When east is red, this rule makes no demand on south. It says nothing
about what happens next.

**Try it.** A reviewer suggests “exactly one lamp is green.” Would that
make a good replacement for the rule?

<details>
<summary>Test the starting state</summary>

Card A would fail immediately. We want to permit the pause at all red.
“At most one” allows zero. “Exactly one” does not.

</details>

## Say how many and which ones

A **quantifier** sets the scope of a claim.

- `∀` means “for every.” Every reachable card satisfies `Safe`.
- `∃` means “there exists.” Some reachable card has east green.
  Show the walk A → B to supply an example.

Try changing “every reachable card” to “every card in the table.”
One card refutes the new statement. Which one? Could the existence
of a path to B guarantee that every waiting eastbound driver gets a turn?

<details>
<summary>Check both answers</summary>

D refutes the broader statement. The path to B establishes a possibility.
A controller could choose A → C → A → C forever instead. “Can happen”
and “will eventually happen” are different promises.

</details>

[Previous — states](01-states.md) · [Foundations](README.md) · [Next — read a TLA+ specification](03-tla.md)
