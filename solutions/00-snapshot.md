# 0. Which lamp makes this snapshot safe?

Try [the snapshot exercise](../lessons/00-start-here.md) first. In your copy of
[Snapshot.lean](../exercises/Snapshot.lean), replace `skip` with this tactic,
keeping the two spaces at the start of the line.

```lean
simp [Safe]
```

`simp` simplifies the goal. The brackets tell it to use the definition of
`Safe`. Here is the calculation for `⟨true, false⟩`, with east first.

| What Lean is checking | What it means |
| --- | --- |
| `true = false ∨ false = false` | Is east red, or is south red? |
| `False ∨ True` | East is green. South is red. |
| `True` | South satisfies the rule. The goal closes. |

Change only the second lamp to `true`. Both equalities now fail. The remaining
goal `⊢ False` asks for a proof of a contradiction. A stronger tactic cannot
turn either green lamp red. Restore the south lamp to `false` and check again.

Try swapping the two lamp values. The same proof works because east now
supplies the other half of the “or”. What would keep the controller from
reaching the forbidden pair in the first place?

[Continue to grants](../lessons/01-one-way.md)
