# Intersection verification

Start with two lamps and a question. Can both turn green? Write your first
Lean 4 proof about a single snapshot, then use TLA+ and TLC to find the
sequence that breaks the rule. As the roads get more complex, follow a
vehicle through the crossing and reproduce a stale sensor event in Python.

## Foundations

**New to both tools?** [Start with the seven Foundations chapters](foundations/README.md).
Use four paper cards to find a bug that two passing tests miss. Learn
the logic behind TLA+, how TLC explores a model and what Lean checks
in a proof. You can read the whole sequence without installing anything.

The final chapter asks [why two red lights can pass every conflict
check](foundations/06-all-red.md). Run the experiment to see the
counterexample when you add the missing requirement.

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

The [service lab](lessons/05-service.md) follows the capstone. Run
`python3 scripts/check.py --lesson 5` to compare a starvation loop
with an execution that stops changing.
[Trace validation](lessons/06-replay.md) uses `--lesson 6` to compare recorded Python events with the TLA+ model. Its evidence includes replayable `.tla` and `.cfg` files.
[The last seat](lessons/07-last-seat.md) brings the same reasoning to a booking race. Try [the offline cinema](labs/cinema.html), then check `--lesson 7`.

The first two lessons include [Lean starters](exercises/). Try each one
before opening its worked solution. The next labs add vehicle clearance
and a protected turn. Each uses a street map, a state diagram and a UML
sequence to connect the traffic problem to the model and proof.

Open the three-page [editable draw.io atlas](diagrams/intersections.drawio) for the street layouts and the controller cycles. The lessons include Mermaid diagrams that GitHub renders inline. Use the [facilitator notes](FACILITATOR.md) for a team session.

## Run the exercises

**Start with [lesson 0](lessons/00-start-here.md).** Install
[Lean](https://lean-lang.org/install/) and run `lean --version` from the
repository root. The [toolchain file](lean-toolchain) selects Lean 4.19.0
when using elan. The first exercise needs only Lean. Expect an unsolved
goal until you replace `skip` in your `practice/` copy.

To check the published starter and solution, use Python 3.10 or newer.

```sh
python3 scripts/check.py --lesson 0
```

**For lessons 1–4**, add Java and the [TLA+ tools JAR](https://github.com/tlaplus/tlaplus/releases/tag/v1.7.4)
(version 1.7.4, TLC 2.19). Set the absolute path below and run all lessons.

```sh
export TLA2TOOLS_JAR=/absolute/path/to/tla2tools.jar
python3 scripts/check.py
```

Use `--lesson 0` through `--lesson 7` to focus on one lesson. Add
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
  The capstone adds `runtime.log` for the Python regressions.

| Lesson | Fixed TLC graph | First invariant violation in the broken model | Lean theorem |
| --- | ---: | ---: | --- |
| 1 | 3 reachable states | State 3 | `OneWay.no_conflicting_green` |
| 2 | 12 reachable states | State 4 | `Clearance.mixed_safe` |
| 3 | 20 reachable states | State 5 | `Clearance.two_way_safe` |
| 4 | 17 reachable states | State 8 | `StaleDeparture.stale_departure_preserves_occupant` |

After attempting the capstone, compare your result with the [worked stale departure solution](solutions/04-stale-departure.md).

## What the models cover

This is a formal-methods tutorial for a simulated intersection. The models assume ideal signals, compliant vehicles, and reliable knowledge of when modeled movements clear. They omit yellow timing, road geometry calculations, pedestrians, sensor faults, emergency operation, and deployment. A movement represents one tracked vehicle slot. The lessons establish modeled safety. Eventual service and maximum wait require separate scheduling assumptions and properties.

The TLA+ specs and Lean proofs describe the same rules using different representations. TLC enumerates reachable states of the configured finite model. The Lean proofs in lessons 1–3 cover reachable states. The capstone proves two facts about how one departure changes an occupant record. Read the transition mapping in each lesson to compare the two.

[Leslie Lamport's TLA+ overview](https://lamport.org/tla/high-level-view.html) · [Lean proof validation](https://lean-lang.org/doc/reference/latest/ValidatingProofs/) · [Agentic Engineering workflow](https://github.com/luislobo/agentic-engineering/blob/0cd089b6bd52bbbf29ab92a9cca67de1a7be44a7/skills/agentic-engineering/SKILL.md)
