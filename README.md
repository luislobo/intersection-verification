# Intersection verification

A hands-on training series for software developers who want to understand what formal verification adds to design and testing. Build a traffic-signal controller as three executable models. Start with two conflicting one-way movements, add vehicles that remain in the intersection after red, and finish with a protected turn.

| Lesson | Road layout | New design problem |
| --- | --- | --- |
| [0. Start with one guarantee](lessons/00-start-here.md) | Two conflicting movements | Write a precise invariant and learn how to read a failed check |
| [1. One-way × one-way](lessons/01-one-way.md) | Eastbound and southbound | Give at most one direction a green |
| [2. Two-way × one-way](lessons/02-mixed.md) | Eastbound, westbound, and southbound | Wait for vehicles to clear before a conflicting green |
| [3. Two-way × two-way](lessons/03-two-way.md) | Four straight movements and one left turn | Group compatible movements and isolate the protected turn |
| [4. Capstone](lessons/04-capstone.md) | Two-way intersection with delayed departure messages | Extend a model, reproduce a new fault, and map it to a regression test |

The three build labs start with a street map, then shows the controller states and a UML sequence. Read the TLA+ actions as possible events. Run TLC on the fixed design and then on the deliberately broken variation. Follow the theorem in Lean 4 and check what fails when you remove the same rule.

Open the three-page [editable draw.io atlas](diagrams/intersections.drawio) for the street layouts and the controller cycles. The lessons include Mermaid diagrams that GitHub renders inline. Use the [facilitator notes](FACILITATOR.md) for a team session.

## Run the exercises

Use Java, Python 3.10 or later, the TLA+ tools JAR, and Lean 4 on your `PATH`. The recorded checks use TLA+ tools 1.7.4 (TLC 2.19) and Lean 4.19.0. [TLA+ tools releases](https://github.com/tlaplus/tlaplus/releases) · [Lean installation](https://lean-lang.org/install/)

From the repository root, set `TLA2TOOLS_JAR` to the JAR's absolute path and run the checker.

```sh
export TLA2TOOLS_JAR=/absolute/path/to/tla2tools.jar
python3 scripts/check.py
```

Use `--lesson 1` through `--lesson 4` to focus on one lesson. Add `--evidence /path/to/new-directory` to keep the tool output, including complete TLC traces and Lean errors. The verification script checks each fixed and broken variant. If a broken variant fails to reproduce the expected result, the script exits with an error.

GitHub Actions runs the same checker for every pull request and each push to `main`. Open a [Formal verification run](https://github.com/luislobo/intersection-verification/actions/workflows/verification.yml) and download the `verification-evidence` artifact. Each lesson folder contains the fixed and broken TLC logs, the Lean proof logs, and the generated `Broken.lean`. Start with the TLC counterexample and `broken.lean.log` to see which rule caught the fault. The capstone also includes `runtime.log` with the controller regression results.

| Lesson | Fixed TLC graph | First invariant violation in the broken model | Lean theorem |
| --- | ---: | ---: | --- |
| 1 | 3 reachable states | State 3 | `OneWay.no_conflicting_green` |
| 2 | 12 reachable states | State 4 | `Clearance.mixed_safe` |
| 3 | 20 reachable states | State 5 | `Clearance.two_way_safe` |
| 4 | 17 reachable states | State 8 | `StaleDeparture.stale_departure_preserves_occupant` |

After attempting the capstone, compare your result with the [worked stale departure solution](solutions/04-stale-departure.md).

## What the models cover

This is a formal-methods tutorial for a simulated intersection. The models assume ideal signals, compliant vehicles, and reliable knowledge of when modeled movements clear. They omit yellow timing, road geometry calculations, pedestrians, sensor faults, emergency operation, and deployment. A movement represents one tracked vehicle slot. The lessons establish modeled safety. Eventual service and maximum wait require separate scheduling assumptions and properties.

The TLA+ specs and Lean proofs describe the same rules using different representations. TLC enumerates reachable states of the configured finite model. Lean proves the stated invariant over all finite executions of its transition relation. Read the transition mapping in each lesson to compare the two.

[Leslie Lamport's TLA+ overview](https://lamport.org/tla/high-level-view.html) · [Lean proof validation](https://lean-lang.org/doc/reference/latest/ValidatingProofs/) · [Agentic Engineering workflow](https://github.com/luislobo/agentic-engineering/blob/0cd089b6bd52bbbf29ab92a9cca67de1a7be44a7/skills/agentic-engineering/SKILL.md)
