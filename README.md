# Intersection verification

Grant East. Reset. Grant South. Both tests pass.

Now repeat the same two grants **without Reset**.
What color are the lights?

## Start here

[Take the five-module course](lessons/course.md). Begin with two passing tests
and four scraps of paper. Write the guarantee and a counterexample before you
draw a state machine. You can complete the first investigation without software.

| Module | Start with | Leave with |
| --- | --- | --- |
| I. Define and specify | [Two passing tests](foundations/00-why.md) | A promise, a success and the nearest forbidden outcome |
| II. Model | [Four cards](foundations/01-states.md) | State, guards, effects and the observation that matters |
| III. Challenge | [A passing controller that never moves](foundations/challenge.md) | A bad transition and a weak rule that misses it |
| IV. Prove | [Read a goal](foundations/05-lean.md) | A checked argument and a fault that breaks it |
| V. Connect, implement and verify | [Delayed departures](lessons/04-capstone.md) | A regression, a replay and a reviewable evidence record |

Repeat the cycle for [cinema seats](lessons/07-last-seat.md) and a
[shared printer](lessons/09-graduation.md). Existing lesson numbers are stable
exercise IDs. The course guide gives the teaching order.

## Downloads

- [White papers (PDF, 24 pages)](https://github.com/luislobo/intersection-verification/releases/download/v1.0.0/Intersection-Verification-White-Papers.pdf) — Follow the same crossing from state machines through TLA+ and Lean 4. The last two pages are a practice sheet and answer key.
- [Teaching kit (ZIP)](https://github.com/luislobo/intersection-verification/releases/download/v1.0.0/Intersection-Verification-Teaching-Kit.zip) — Includes the PDFs, six workshops, interactive labs, lessons, models, exercises and worked solutions.

Extract the ZIP and keep the folders together. Open `workshops/index.html`
for the slides or `labs/index.html` for the crossing. Both work offline
in a browser. To run the models and proofs, follow the [setup instructions](#run-the-exercises).

![One-way crossing. The yellow car faces east, the blue car faces south and both signals say STOP.](diagrams/scenes/start.jpg)

## Foundations

[Try the experiment](foundations/00-why.md). You’ll need a pen and four
scraps of paper. If you’d like to try the buttons first, open
[the crossing](labs/index.html) locally. Choose **Independent lamps**.
Grant east, then south. Leave **Clear** alone.

In [the short chapters](foundations/README.md), you’ll draw the bug, ask
a model checker to find it and learn to read a proof. Along the way,
you’ll meet [a bug our own safety proof missed](foundations/06-all-red.md).
You can read the whole story without installing anything.

## White papers

Follow one crossing through three short papers. Read them offline in a
browser or print them on A4. The [series guide](papers/README.md) connects
the experiments and explains how to reproduce the results.

1. [State machines](papers/01-state-machines.html) — Draw four cards and find the bug that two passing tests miss.
2. [TLA+ and TLC](papers/02-tla-and-tlc.html) — Trace the conflicting greens, repair the grant and discover how one road can still wait forever.
3. [Lean 4](papers/03-lean-4.html) — Prove the repaired rules safe, break one branch and see why an all-red controller can still pass the proof.

Try the [practice sheet](papers/practice.html). Predict the
results of four faulty changes, then compare your answers with the logs.

## Teach a 30-minute workshop

Open [the slides](workshops/index.html) in a browser from a local checkout
and select **Sessions**. Each of the six workshops pairs 15 minutes of
theory with 15 minutes of whiteboard practice. The diagrams, answers and
speaker notes work offline. See the [presenter guide](workshops/README.md)
for timing, keyboard controls and links to the checked lessons.

## Browser labs and references

See [browser setup and tests](labs/README.md). Open [the crossing](labs/index.html) in a browser from a local checkout.
Choose the signal policy, inspect the event history and step through a
Lean proof. The offline walkthrough illustrates the checked examples.
Use the commands below to run TLC and Lean themselves.

[References and further resources](REFERENCES.md) credits the source of
each teaching technique and points to deeper material.

## Hands-on lessons

| Lesson | Road layout | What you will do |
| --- | --- | --- |
| [0. Your first Lean proof](lessons/00-start-here.md) | Two conflicting movements | Read a goal, prove one snapshot safe and explain a contradiction |
| [1. One-way × one-way](lessons/01-one-way.md) | Eastbound and southbound | Trace overlapping grants and prove every allowed step leaves a red lamp |
| [2. Two-way × one-way](lessons/02-mixed.md) | Eastbound, westbound, and southbound | Wait for vehicles to clear before a conflicting green |
| [3. Two-way × two-way](lessons/03-two-way.md) | Four straight movements and one left turn | Group compatible movements and isolate the protected turn |
| [4. Capstone](lessons/04-capstone.md) | Two-way intersection with delayed departure messages | Extend a model, reproduce a new fault, and map it to a regression test |

The first two lessons include [Lean starters](exercises/). Try each one
before opening its worked solution. The next labs add vehicle clearance
and a protected turn. Each uses a street map, a state diagram and a UML
sequence to connect the traffic problem to the model and proof.

Open the three-page [editable draw.io atlas](diagrams/intersections.drawio) for the street layouts and the controller cycles. The lessons include Mermaid diagrams that GitHub renders inline. Use the [facilitator notes](FACILITATOR.md) for a team session.

## Applied labs

Continue with the same crossing, then use the method in a cinema.

| Lesson | What learners discover | Check |
| --- | --- | --- |
| [5. A green light that never comes](lessons/05-service.md) | A safe controller can keep one road waiting forever. | `--lesson 5` |
| [6. Replay a controller trace](lessons/06-replay.md) | The first wrong observation precedes the conflicting green. | `--lesson 6` |
| [7. One seat, two confirmations](lessons/07-last-seat.md) | A single database owner can hide two promises. [Try the cinema](labs/cinema.html). | `--lesson 7` |
| [8. Lost responses and retries](lessons/08-retries.md) | A request identity lets a service distinguish a retry from a new sale. | `--lesson 8` |

**[9. Graduation project](lessons/09-graduation.md)** — Investigate
a shared printer that loses accepted work. Submit a model, proof,
counterexample and executable regression for [peer assessment](FACILITATOR.md#graduation-review).
This independent assignment has no `--lesson 9` command.

## Can a passing checker miss a car?

Every [capstone](lessons/04-capstone.md) run changes one word in the
invariant and repeats the search. Compare the same faulty controller under
both rules. The [optional PDD Kit and Conformance extension](verification/README.md)
packages the evidence and compares the Python and Lean handlers.

## Run the exercises

After the [paper challenge](foundations/challenge.md), try the
[lesson 0 proof starter](lessons/00-start-here.md). Install
[Lean](https://lean-lang.org/install/) and run `lean --version` from the
repository root. The [toolchain file](lean-toolchain) selects Lean 4.19.0
when using elan. The first exercise needs only Lean. Expect an unsolved
goal until you replace `skip` in your `practice/` copy.

To check the published starter and solution, use Python 3.10 or newer.

```sh
python3 scripts/check.py --lesson 0
```

**For lessons 1–8**, add Java and the [TLA+ tools JAR](https://github.com/tlaplus/tlaplus/releases/tag/v1.7.4)
(version 1.7.4, TLC 2.19). Set the absolute path below and run all lessons.

```sh
export TLA2TOOLS_JAR=/absolute/path/to/tla2tools.jar
python3 scripts/check.py
```

Use `--lesson 0` through `--lesson 8` to focus on one lesson. Add
`--evidence /path/to/new-directory` to keep the logs and generated Lean files.

## What CI checks

[GitHub Actions](https://github.com/luislobo/intersection-verification/actions/workflows/verification.yml)
runs the same checker on pull requests and pushes to `main`. Download
`verification-evidence` and open the folder for the lesson.

- **Lessons 0 and 1** check that the starter leaves the intended goal open.
  The checker inserts the Lean block from the [snapshot](solutions/00-snapshot.md)
  or [grant](solutions/01-grants.md) solution into a copy of the starter.
  It checks `Solved.lean` and its theorem dependencies, then introduces two
  greens in `ExerciseBroken.lean`. Compare `starter.lean.log`,
  `solution.lean.log` and `exercise-broken.lean.log`.
- **Foundations F6** runs with `--lesson 1`. Inside `lesson-1/` compare
  `AllRedSafety`, `AllRedEffect` and `GrantEffect`. Each has a TLC log,
  a generated Lean file and its proof log. The checker requires both
  tools to accept the no-conflict rule on the stuck grant, reject the
  incorrect effect and accept the repair.
- **Lessons 1–4** check the fixed TLC and Lean models and require the
  deliberate faults to reproduce their expected failures. Compare the
  broken TLC trace with `Broken.lean` and `broken.lean.log`.
  Before proving the capstone, compare `StaleDepartureBroken.tlc.log` with
  `RecordedOnly.tlc.log`. The generated `StaleDeparture.tla` in the evidence
  folder has the weakened invariant. Keep it separate from the source model.
  The capstone adds `runtime.log` for the Python regressions.

- **Lessons 5–8** check progress assumptions, trace agreement, seat
  claims and retries. In [lesson 5](lessons/05-service.md#can-a-broken-controller-pass),
  compare `StarveSouth.tlc.log` with `OmitSouth.tlc.log` to see how a
  missing promise hides a bug. CI repeats the experiment for East and
  rejects missing checks in `Rotate.cfg`.
  The `lesson-6` folder includes two recorded traces,
  the TLA+ modules and configuration for replay. Lesson 8 includes the
  Python transaction tests. The [optional browser checks](labs/README.md)
  run separately from CI.

| Lesson | Fixed TLC graph | First invariant violation in the broken model | Lean theorem |
| --- | ---: | ---: | --- |
| 1 | 3 reachable states | State 3 | `OneWay.no_conflicting_green` |
| 2 | 12 reachable states | State 4 | `Clearance.mixed_safe` |
| 3 | 20 reachable states | State 5 | `Clearance.two_way_safe` |
| 4 | 17 reachable states | State 8 | `StaleDeparture.stale_departure_preserves_occupant` |

After attempting the capstone, compare your result with the [worked stale departure solution](solutions/04-stale-departure.md).

## What the models cover

Lessons 1–3 assume ideal signals and vehicles that obey them. Lessons 2
and 3 track one vehicle slot per movement. In lessons 4 and 6, a car can
leave before the controller hears about it. A duplicate departure can
then arrive while another car occupies the same lane.

Lesson 5 checks recurring service under constant demand, alternation and
a progress assumption. It gives no time limit on a red light. The models
omit yellow timing, road geometry, pedestrians and emergency operation.
They cannot certify a real intersection.

The booking labs use a small fixed set of requests and specify which
steps are atomic. The examples do not verify a production database or printer.

The TLA+ specs and Lean proofs describe the same rules using different representations. TLC enumerates reachable states of the configured finite model. The Lean proofs in lessons 1–3 cover reachable states. The capstone proves two facts about how one departure changes an occupant record. Read the transition mapping in each lesson to compare the two.

## References and further resources

The [annotated reading list](REFERENCES.md) credits the teaching ideas
and explains how the labs adapt them. Start with Leslie Lamport on
TLA+, Hillel Wayne on temporal properties and the Lean team's proof
tutorial. The practical examples draw on Markus Kuppe, Prisma and
Malcolm Featonby.
