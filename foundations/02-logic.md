# F2 · The math behind four cards

Write down just the directions showing green. This **set** is a collection
where order and duplicates do not matter. The empty set `{}` means
every lamp is red. Another way to record the same information is a pair
of yes/no values, one per lamp. In a pair, order matters.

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

## Translate a sentence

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
