# F5 · Read a Lean 4 goal

“Pick any button,” Mara says. “After East, I can point to South.
After South, I can point to East. After Clear, I can point to either.”

What is she pointing at? A red lamp. If she can always find one,
both lamps can’t be green together. You just heard a proof by cases.

Now suppose someone edits the South button and forgets to update
that explanation. Lean can check whether it still works. We’ll start
by teaching it what we mean by a red lamp.

## Values and claims

In [Snapshot.lean](../exercises/Snapshot.lean), `Lamps` is a type with
two named fields. Each field holds a Boolean, either `true` or `false`.
Here `true` means green.

| Expression | Read it aloud | Kind |
| --- | --- | --- |
| `s : Lamps` | The name `s` stands for a pair of lamps. | A variable with a type |
| `s.east` | Is east green? | A value of type `Bool` |
| `s.east = false` | East is red. | A proposition of type `Prop` |
| `Safe s` | At least one lamp in this pair is red. | A proposition to prove |

```lean
def Safe (s : Lamps) : Prop := s.east = false ∨ s.south = false
```

`def` introduces a definition. `:=` gives its meaning. `∨` is the
inclusive “or” from [F2](02-logic.md). You can apply `Safe` to any
pair, including the forbidden one. Writing a proposition gives you
a question. A **theorem** needs an answer that Lean can check.

## A first proof on paper

A **goal** is the claim you still need to establish. The symbol `⊢`
means “show that.” Consider the goal below.

```text
⊢ Safe { east := false, south := true }
```

Substitute the two values into the definition. Is `false = false` or
`true = false`? The left side holds. East being red is enough.

A **tactic** is an instruction for building a proof. After `by`, the
tactic `skip` does nothing, leaving the goal visible. `simp` simplifies
expressions using known rules. You can tell it which definitions to
expand. A finished proof leaves no goals and uses no placeholders.

## How do you handle an unknown pair?

The [grant exercise](../exercises/Grants.lean) gives you this context.

```text
s t : Lamps
step : Step s t
⊢ Safe t
```

Read above the line first. You know the controller took an allowed
step from `s` to `t`. The definition of `Step` has three **constructors**,
one for each way to make a step. The tactic `cases step` splits the
work according to which constructor supplied that evidence.

```mermaid
flowchart TD
    Q["Show the destination is safe"] --> E["Grant east"]
    Q --> S["Grant south"]
    Q --> C["Clear"]
    E --> R["South is red"]
    S --> L["East is red"]
    C --> B["Both are red"]
```

Each branch now looks like the paper proof. The checker makes you
account for every branch, including the one you might have forgotten
to test. A proof about one step and an argument for the starting
state together explain the invariant here.

## An error message is a clue

You will see an error the first time you try the starter exercise.
That’s intentional. Leave the file open and find the very last goal.
What would you try if you were explaining it to Mara?

| Message | What to investigate first |
| --- | --- |
| `unsolved goals` | What remains after the last tactic? An unfinished argument can still be true. |
| `⊢ False` after simplifying a concrete lamp pair | Check the pair by hand. Two greens contradict the claim. |
| `type mismatch` | Compare what the proposed evidence says with what the theorem requires. |

**Try it.** Suppose a classmate has shown only that `Safe t` holds
after every grant. Does this let you tell which lamp turned green?

<details>
<summary>Check the strength of the claim</summary>

No. The statement permits A, B and C. Ask for the actual destination
of a particular grant. That is the experiment in F6.

</details>

The Lean team's *Theorem Proving in Lean 4* explains
[propositions and proofs](https://lean-lang.org/theorem_proving_in_lean4/Propositions-and-Proofs/)
and [tactics](https://lean-lang.org/theorem_proving_in_lean4/Tactics/).

[Previous — TLC](04-tlc.md) · [Foundations](README.md) · [Next — the all-red experiment](06-all-red.md)
