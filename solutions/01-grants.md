# 1. Why is the next state safe?

Try [the grant exercise](../lessons/01-one-way.md) first. Replace the `skip`
line in your copy of [Grants.lean](../exercises/Grants.lean) with these lines,
indenting the whole block two spaces under `by`.

```lean
cases step with
| grantEast => simp [Safe]
| grantSouth => simp [Safe]
| clear s => simp [Safe]
```

`cases step` uses the evidence that a transition actually happened. Each
branch learns the precise value of `t` from one constructor of `Step`.

| Branch | New lamps `⟨east, south⟩` | Why `simp [Safe]` works |
| --- | --- | --- |
| `grantEast` | `⟨true, false⟩` | South is red, exactly the snapshot from stage 0. |
| `grantSouth` | `⟨false, true⟩` | East is red. |
| `clear s` | `⟨false, false⟩` | Both lamps are red regardless of the old state `s`. |

The [full proof](../models/lean/OneWay.lean) writes this as
`cases step <;> simp [Safe]`. The operator `<;>` runs the tactic on the right
on **every** goal produced on the left.

## Why the broken branch matters

Let `grantSouth` go from `⟨true, false⟩` to `⟨true, true⟩`. Now that branch
asks for `False`. TLC supplies a missing piece of the diagnosis. A legal
`GrantEast` from all red actually reaches the starting state of that bad
step. A failed step proof alone would leave reachability open.

Restore `grantSouth` to start at all red and end with only south green.
Recheck the proof. In a controller test, request east, hold the grant,
then request south. Check the lamps after each event. South must wait for
east to clear if the first grant stays active.

[Return to stage 1](../lessons/01-one-way.md) · [Next, occupancy](../lessons/02-mixed.md)
