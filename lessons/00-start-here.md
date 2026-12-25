# 0. Can these two lights be green together?

This is the first proof exercise. Before using Lean, [draw the reachable states](../foundations/01-states.md)
and [challenge the safety rule](../foundations/challenge.md).

Freeze the simulator. Hide the log. Can a single picture prove
that the rule “at least one lamp is red” has been broken?

Follow the yellow car to the right and the blue car down.
For a warm-up, [try the two buttons](../foundations/00-why.md).

![One-way crossing. The yellow car faces east, the blue car faces south and both signals say STOP.](../diagrams/scenes/start.jpg)

Our first rule is **at least one lamp must be red**. Either direction can
have green. Both can wait. Mark the forbidden row before you run Lean.

| East | South | Lean value `⟨east, south⟩` |
| --- | --- | --- |
| Red | Red | `⟨false, false⟩` |
| Green | Red | `⟨true, false⟩` |
| Red | Green | `⟨false, true⟩` |
| Green | Green | `⟨true, true⟩` |

## Read your first goal

You only need [Lean 4.19.0](../README.md#run-the-exercises) for this exercise.
From the repository root, make a personal copy of the [starter](../exercises/Snapshot.lean).
Keep editing that copy on later runs.

```sh
mkdir -p practice
cp -i exercises/Snapshot.lean practice/Snapshot.lean
lean practice/Snapshot.lean
```

If your first instinct on seeing `error: unsolved goals` is to check
your installation, give it a second. Lean read your file, found the
place we left unfinished, and printed exactly what’s missing. Start
with the last line. [F5](../foundations/05-lean.md) walks through another one.

```text
⊢ Safe { east := true, south := false }
```

Read `⊢` as “show that.” Point to the row this describes. Which lamp could
you use as evidence?

Open `practice/Snapshot.lean`. A `structure` groups named fields into a type.
Here the type is `Lamps` and each field has type `Bool`. The value `true`
means green. Lean accepts both the named fields above and the short pair
from the table.

```lean
def Safe (s : Lamps) : Prop := s.east = false ∨ s.south = false
```

Read this from left to right. `Safe` takes a snapshot `s` of type `Lamps`.
Its result has type `Prop`, a statement you can try to prove. The symbol
`∨` means “or,” including the case where both sides hold. A field like
`s.east` is a value. The expression `s.east = false` is a claim about it.

## Write a proof, then challenge it

1. Find `theorem east_only_safe`. The claim comes after the colon. The
   indented lines after `by` tell Lean how to prove it. The starter tactic
   `skip` leaves the goal untouched.
2. Replace `skip` with a tactic that simplifies the goal. Use `simp` and
   give it the definition to expand in square brackets. For a definition
   named `Ready` you would write `simp [Ready]`. Which name belongs here?
3. Save and run `lean practice/Snapshot.lean` again. A successful run is
   silent. If the goal still mentions `Safe`, check the definition name
   and the indentation. A syntax error tells you to fix the file first.
4. Keep the proof. Change **only** the pair in the theorem to
   `⟨true, true⟩`. Predict the result and rerun Lean. This time `⊢ False`
   means the claim has reduced to a contradiction. Say why neither side
   of the “or” can hold. Restore `⟨true, false⟩` and check again.

[Compare with the worked calculation](../solutions/00-snapshot.md) once
you have tried both runs. To replay the published exercise and its failure
with Python 3.10 or newer, run `python3 scripts/check.py --lesson 0`.
That command checks the course files. Use `lean` to check your own copy.

## From one photograph to a whole run

Now open the log. Which button produced this picture?
Your proof never mentioned a button. **Can the controller ever get there?** A rule that
holds initially and in every state the controller can reach is an
*invariant*. In [stage 1](01-one-way.md) you will check the events that
change the lamps.

Use the same routine as the intersection grows. Predict a bad sequence,
observe the failure, diagnose the first wrong step, recheck the repair,
then describe a test for a real implementation.

| Evidence | Question to ask |
| --- | --- |
| State diagram | What can the controller remember, and which event changes it? |
| Sequence diagram | Which events occur, and in what order? |
| TLA+ and TLC | Which reachable sequence breaks this rule within this model? |
| Lean 4 | Which assumptions and cases justify the claim? |
| Runtime regression test | Can the selected failure occur at the implementation boundary? |

[Setup](../README.md#run-the-exercises) · [Next, one-way streets](01-one-way.md)
