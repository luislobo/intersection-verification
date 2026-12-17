# One crossing, three white papers

Two signal tests pass. Remove a single reset and run the same commands.
Follow the result from a drawing to a TLC trace to a Lean proof.
Start with four cards and a pen. Every failure can be reproduced.

| Paper | Question | What to bring to a review |
| --- | --- | --- |
| I · [State machines](01-state-machines.html) · 6 pages | Can two handlers pass their own tests and still give both roads green? | Four cards, the shortest failing sequence and a corrected transition table. |
| II · [TLA+ and TLC](02-tla-and-tlc.html) · 8 pages | Can a permitted sequence reach the bad card? Can one road wait forever? | A trace, a repair and the missing service promise that lets a faulty design pass. |
| III · [Lean 4](03-lean-4.html) · 8 pages | Why does every repaired step leave at least one lamp red? | A checked proof by cases, a rejected branch and a regression test design for both request orders. |

## Try the four mistakes

Use the [two-page practice sheet](practice.html) before reading the papers
or at the end of a workshop. Start with page 1 alone. Predict which
checks pass, then compare the results on page 2 with the evidence.
Which mistake could slip through your next review?

## Follow one fault across the series

Start with a pencil. Try the two clicks on the cover of Paper I.
Compare your drawing with the diagram on page 3. On page 4 of
Paper II, find your two actions in the three states of the TLC trace.
On page 5 of Paper III, find the same bad destination in the South branch.
Why does knowing that East alone was reachable matter?

Now leave both lamps red after accepting a grant. Paper I (page 5)
introduces the extra observation you need. Paper II (page 5) checks the
grant's effect. Paper III (page 7) shows why the safety proof survives
this bug. Even a correct grant may never be scheduled. Return to Paper II
(pages 6–7) to investigate that separate promise.

## Reproduce the results

You can read all three papers offline. Open the first HTML file in a
browser and use the links above the cover to switch papers. Keep
`paper.css` and the sibling `diagrams/scenes/` directory with the papers.
For A4 PDFs, print at 100% with background graphics enabled and browser
headers and footers disabled.

- Paper I needs only four scraps of paper. Try [workshop 1](../workshops/index.html#1/1).
- Paper II starts with [OneWay.tla](../models/tla/OneWay.tla). The direct check needs Java and the TLA+ tools JAR. Compare [overlap enabled](../models/tla/OneWayBroken.cfg) with [overlap disabled](../models/tla/OneWay.cfg).
- Paper III starts with Lean 4.19.0 and practice copies of [Snapshot.lean](../exercises/Snapshot.lean) and [Grants.lean](../exercises/Grants.lean). Check your work against the [worked solution](../solutions/01-grants.md) and [reachable-state proof](../models/lean/OneWay.lean).

For the full experiments, follow the [course setup](../README.md#run-the-exercises).
Run these from the repository root, choosing fresh output directories on
each run. Lesson 0 checks the first Lean exercise. Lesson 1 reproduces the
shared signal example. Lesson 5 checks the loop that starves South.

```sh
python3 scripts/check.py --lesson 0 --evidence run-00
python3 scripts/check.py --lesson 1 --evidence run-01
python3 scripts/check.py --lesson 5 --evidence run-05
```

The checker expects the faulty examples to fail and the repaired examples
to pass. It checks the course files. Run `lean` on your practice copies
separately. The models describe permissions at a simplified crossing.
They do not certify a deployed controller.

[Sources and attribution](../REFERENCES.md) · [Foundations](../foundations/README.md) · [Course home](../README.md)
