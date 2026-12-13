# F0 · Two passing tests and a collision course

Two one-way streets cross. One lamp controls traffic going east, the
other controls traffic going south. A green lamp gives permission to
enter. A **grant** is the controller’s decision to give that permission. Ignore turn signals, timing and cars already inside for now.

![One-way crossing. The yellow car faces east, the blue car faces south and both signals say STOP.](../diagrams/scenes/start.jpg)

You're reviewing a change to the controller. Both tests pass.

| Starting lamps | Event | Observed result |
| --- | --- | --- |
| Both red | Grant east | Only east is green |
| Both red | Grant south | Only south is green |

Each lamp has its own handler. A handler checks that its own lamp is
red before turning it green. It leaves the other lamp alone.

**Try it.** Run the first test with your finger on the map. Now run the
second **without resetting the lights**. What third test would you write?

<details>
<summary>Check your prediction</summary>

The first grant leaves south red. South's handler sees red, so it turns
south green. Both lamps are now green. A third test can submit the two
grants in order and check the lamps after each event. Repeat in reverse
order. The bug needs no simultaneous requests.

</details>

## Three ways to investigate one bug

A **model** is a deliberate simplification. Ours remembers permissions.
A **specification** describes what changes are allowed. A **property**
states something we want to be true. Here the property is “east and
south never have green together.”

| Tool | Question | Evidence |
| --- | --- | --- |
| An implementation test | What does our code do for these two requests? | Observed lamp values for that run |
| TLA+ and its model checker TLC | Can any allowed sequence in this finite model lead to both greens? | A sequence that breaks the rule, or a completed search |
| Lean 4 | Given these definitions and rules, why must at least one lamp stay red? | A proof checked against the precise statement |

Two tests can miss an order. A model can omit an event. A proof can
establish a rule that is too weak. Each result is useful once you know
the question it answers.

## Your first review

A teammate says, “We checked the lights. Cars can never collide.”
What information would you need before you could agree?

<details>
<summary>One missing fact</summary>

A driver might still be crossing when their light turns red. The two
lamp values say nothing about occupancy. In [lesson 2](../lessons/02-mixed.md)
we will remember who is inside. For now we will claim only that the
two signals never authorize entry together.

</details>

[Foundations](README.md) · [Next — draw the possible states](01-states.md)
