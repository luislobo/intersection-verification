# Foundations · Learn with one intersection

New to formal verification? Start with [two passing tests](00-why.md).
You need a pencil and four scraps of paper. The diagrams and short
exercises work without installing software. F6 includes an optional
replay with the same tools as the labs.

```text
                    South
                      ↓
                    [red]
                      │
East ───► [red] ──────┼──────
                      │
```

Keep one question in mind. **What would convince you that a signal
controller does what you asked?** Each chapter adds one way to answer.
Make a prediction before opening the answer boxes.

| Chapter | What you will be able to do |
| --- | --- |
| [F0 · Why verify?](00-why.md) | Find a sequence that two passing tests missed. |
| [F1 · States and transitions](01-states.md) | Draw the reachable states and defend an invariant. |
| [F2 · Logic and sets](02-logic.md) | Translate a rule between lamp colors, sets and propositions. |
| [F3 · TLA+](03-tla.md) | Read a guard and decide whether a proposed step is allowed. |
| [F4 · TLC](04-tlc.md) | Diagnose a counterexample and distinguish safety from liveness. |
| [F5 · Lean 4](05-lean.md) | Read a proof goal and explain why splitting it into cases helps. |
| [F6 · The all-red experiment](06-all-red.md) | Find the missing requirement when a broken controller passes its checks. |

## Check your understanding

Before opening the [first Lean exercise](../lessons/00-start-here.md),
explain these three situations to a teammate.

1. You can draw a card with both lights green. How could you show that
   the controller can actually reach it?
2. Lean leaves a goal open. What would help you distinguish an incomplete
   proof from a false rule?
3. Every grant leaves at least one lamp red. What promise is still missing?

<details>
<summary>Compare explanations</summary>

1. Supply a walk from the initial state with a legal action at each step.
   A picture of the final state alone cannot supply that history.
2. Substitute concrete lamp values. A counterexample disproves the rule.
   An open goal without a counterexample might need another proof step.
3. Check which lamp a specific grant turns green. Then consider a separate
   question about whether waiting drivers ever receive grants.

</details>

[Start F0](00-why.md) · [Go to the labs](../README.md#hands-on-lessons) · [Facilitator notes](../FACILITATOR.md)
