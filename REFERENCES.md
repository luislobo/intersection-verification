# References and further resources

The exercises, diagrams and controllers here are teaching models of simplified systems. The following authors and projects informed their design. Each entry explains what to look for when you follow the link.

## Workshops and white papers

The [six workshops](workshops/README.md) and [three white papers](papers/README.md)
follow the same crossing. Papers I and II use Lamport’s state and step
vocabulary, Wayne’s treatment of actions and progress, and Prisma’s cinema
example. Paper III uses the Lean team’s account of propositions, tactics
and inductive types. Each paper ends with links for further reading.
The workshops also draw on Kuppe’s trace validation work and Featonby’s
treatment of retries. See the speaker notes for individual credits.

## From cards to specifications

- Leslie Lamport, [A High-Level View of TLA+](https://lamport.azurewebsites.net/tla/high-level-view.html). The distinction between states, steps and behaviors underlies [Foundations F1–F4](foundations/README.md).
- Hillel Wayne, [Temporal Properties](https://learntla.com/core/temporal-logic.html) and [Action Properties](https://learntla.com/core/action-properties.html) in *Learn TLA+*. F4, F6 and [lesson 5](lessons/05-service.md) apply the distinctions between invariants, changes, stuttering and fairness to grants.
- The TLA+ community, [TLA+ By Example](https://learning.tlapl.us/). Its progressive browser exercises inspired the [interactive crossing](labs/index.html). Our offline exercises simulate individual schedules. For a real model check use the course checker or run a specification on their site.

## Reading proofs

- The Lean team, *Theorem Proving in Lean 4*, [Propositions and Proofs](https://lean-lang.org/theorem_proving_in_lean4/Propositions-and-Proofs/) and [Tactics](https://lean-lang.org/theorem_proving_in_lean4/Tactics/). Follow how tactics change the proof state, then try the lamp cases in [F5](foundations/05-lean.md).
- The Lean team, [Inductive Types](https://lean-lang.org/theorem_proving_in_lean4/Inductive-Types/) in *Theorem Proving in Lean 4*. Compare the constructors of `Step` and `Reachable` on pages 4 and 6 of [Paper III](papers/03-lean-4.html).
- David Thrane Christiansen, [Functional Programming in Lean](https://lean-lang.org/functional_programming_in_lean/). For developers moving from executable definitions to proofs about the functions they wrote.
- The Lean team, [Validating a Lean Proof](https://lean-lang.org/doc/reference/latest/ValidatingProofs/). Background for the dependency reports printed by the lab checker.

## Tools and workflow

- [TLA+ tools releases](https://github.com/tlaplus/tlaplus/releases/tag/v1.7.4) and [Lean installation](https://lean-lang.org/install/). See [setup](README.md#run-the-exercises) for the versions used to generate course evidence.
- Luis Lobo, [Agentic Engineering](https://github.com/luislobo/agentic-engineering). The course applies its practice of mapping a transition rule to a model, a proof, a deliberate failure and an implementation check.

## Implementation traces

- Markus Kuppe, [BlockingQueue](https://github.com/lemmy/BlockingQueue), and the [TLA+ Wiki on trace validation](https://www.docs.tlapl.us/using:tlc:trace_validation). [Lesson 6](lessons/06-replay.md) adapts the idea of checking recorded observations against a specification to a small deterministic Python scenario with explicit environment events. It uses the existing capstone transitions.

## Cinema reservations

- Prisma, [Reserving a seat at the cinema](https://www.prisma.io/docs/orm/v7/prisma-client/queries/transactions#scenario-reserving-a-seat-at-the-cinema). The [interactive sale](labs/cinema.html) and [lesson 7](lessons/07-last-seat.md) adapt the stale-read example. The lab adds a history of confirmations and models an atomic conditional claim for one sale without releases.

## Retries and late messages

- Malcolm Featonby, AWS Builders' Library, [Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/). [Lesson 8](lessons/08-retries.md) applies request identity, repeated responses, changed intent and late messages to a one-seat ledger with two reservation keys. Its atomic methods are an explicit teaching assumption.

## Adding a resource

Credit the author or project where the idea first appears. Link to the primary source here and say what the course borrowed or changed. For reused code or assets, retain the required copyright, license and attribution notices with the material.

[Course home](README.md)
