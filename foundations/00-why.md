# F0 · Two passing tests and a collision course

You’ve probably reviewed a change like this. Small diff. Sensible
variable names. A test for each new handler. You’re halfway through
typing “Looks good” when your teammate reaches for the mouse.

“Want to see it run?”

Mara’s simulator has two one-way streets. Follow the yellow car to the
right and the blue car down. Where do those paths meet?

![One-way crossing. The yellow car faces east, the blue car faces south and both signals say STOP.](../diagrams/scenes/start.jpg)

A green light gives one driver permission to enter. We’ll call the
decision to give that permission a **grant**. Watch the first column
while Mara runs her tests.

| Starting lamps | Event | Observed result |
| --- | --- | --- |
| Both red | Grant east | Only east is green |
| Both red | Grant south | Only south is green |

She presses Reset between tests, as any careful developer would.

Here’s the entire rule for each button. Look at **your own** lamp.
If it’s red, turn it green. Leave the other lamp alone.

Try it with your hands. A fist means red. An open hand means green.
Your left hand plays east, your right hand plays south. Start with
two fists. Grant east.
Leave your left hand exactly where it is. Now grant south.

**How many open hands are you looking at?** Which line in the tests
would have caught that?

<details>
<summary>Check your prediction</summary>

Two. Both drivers have permission. Neither test caught it because each
one began with two fists. And you had time to read a whole sentence
between grants. We can rule out “the clicks were too close together.”

Keep the two original tests. Add a third that asks for south while east
is still green. Inspect both lamps immediately. Then swap the order.

</details>

## “Should I delete the reset?”

Keep it. You want each test to start in a known state. What’s missing
is a test that tells a longer story. Mara adds it, watches it fail,
and asks a harder question. “What other stories did we forget?”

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

Mara drafts a release note. “We checked the lights. Cars can never collide.”
What information would you need before you could agree?

<details>
<summary>One missing fact</summary>

A driver might still be crossing when their light turns red. The two
lamp values say nothing about occupancy. In [lesson 2](../lessons/02-mixed.md)
we will remember who is inside. For now we will claim only that the
two signals never authorize entry together.

</details>

[Foundations](README.md) · [Next — draw the possible states](01-states.md)
