# One crossing, three white papers

Start with a question that fits on four cards. Can the controller give
East and South permission to enter together? Carry the same names, fault,
repair and limits through the series so readers can tell what each tool adds.

## I · State machines

[Read the first paper](01-state-machines.html) locally in a browser. It
includes a card exercise, a failing trace, a repaired transition table,
a safety argument and the all-red challenge. No installation is needed
to work through the argument. To create a print copy, select A4, 100%
scale and background graphics. Disable browser headers and footers.

Keep the sibling `diagrams/scenes` folder with the HTML paper for the three
cover images. The printed PDF embeds those images.

Try [workshop 1](../workshops/index.html#1/1) with a partner. Bring the
four cards back for the two continuations below. These are outlines for
future papers.

## II · TLA+ and TLC — planned

**Opening question.** Did we miss an order of requests when drawing the
arrows? Start from page 4 of Paper I and ask the reader to predict the
reachable cards before showing any output.

1. Translate the green set, initial condition, guard and effect into
   [OneWay.tla](../models/tla/OneWay.tla). Explain old and primed values,
   alternatives in `Next` and why an unchanged observation is allowed.
2. Compare [the faulty configuration](../models/tla/OneWayBroken.cfg) with
   [the repaired one](../models/tla/OneWay.cfg). Annotate the two grants
   that reach Both at state 3. Contrast a path length with the three
   distinct reachable states of the repair.
3. Revisit the [stuck grant](../foundations/06-all-red.md). Add the missing
   effect claim. Then distinguish it from [recurring service](../lessons/05-service.md)
   by removing one road’s promise and comparing the two TLC verdicts.
4. Close with the boundary of the finite exploration. Which rule explains
   why every permitted step of the repaired machine ends safely?

**Reader deliverable.** Run `python3 scripts/check.py --lesson 1 --evidence run-01`
and annotate a trace using the names of the cards. Use a fresh output
directory each time. Bring the state before the bad grant to Paper III.

## III · Lean 4 — planned

**Opening question.** Can a proof checker verify the argument on page 4
of Paper I, including the step that fails when we change the South rule?

1. Map a set of lamps to a pair of Booleans in East, South order. Read
   the goal in [Snapshot.lean](../exercises/Snapshot.lean) and discharge
   one equality. Show how two green lamps produce a false goal.
2. In [Grants.lean](../exercises/Grants.lean), split the proof into
   grantEast, grantSouth and clear. Check the [worked solution](../solutions/01-grants.md).
   Replace the South constructor with the overlapping rule from Paper II.
   Use the trace to show why the bad source state is reachable.
3. Use [OneWay.lean](../models/lean/OneWay.lean) to connect the initial
   state and the step theorem to all reachable snapshots. Compare the
   representations carefully. Lean's Clear accepts an already-red state.
   The TLA+ action requires a nonempty green set, while the specification
   permits an unchanged observation. Neither tool checks their equivalence here.
4. Reuse the stuck grant to separate a proved statement from the requirement
   a developer meant to write. End with a regression test for both orders
   of requests and a review of the atomicity assumption.

**Reader deliverable.** A checked proof, a deliberately rejected branch,
and a short explanation of what the proof, trace and implementation test
each establish.

[Teaching sources and attribution](../REFERENCES.md) · [Course home](../README.md)
