# F0 · Two passing tests and a collision course

Two buttons. Two tests. Each button turns its own light green.
Both tests pass. There’s still a way to give both streets green
at once. How many clicks will it take?

Write two promises first. What must happen when an east grant succeeds?
What must never happen when someone requests south next? Keep both answers
beside your drawing. You will use them to judge three different controllers.

Follow the yellow car to the right and the blue car down. Where
do those paths meet?

![One-way crossing. The yellow car faces east, the blue car faces south and both signals say STOP.](../diagrams/scenes/start.jpg)

A green light gives permission to enter. We’ll call the
decision to give that permission a **grant**. Look closely at
the first column of these test results.

| Starting lamps | Event | Observed result |
| --- | --- | --- |
| Both red | Grant east | Only east is green |
| Both red | Grant south | Only south is green |

There’s a hidden step between the two rows. Reset puts both lights back on red.

Here’s the entire rule for each button. Look at **your own** lamp.
If it’s red, turn it green. Leave the other lamp alone.

Try it with your hands. A fist means red. An open hand means green.
Use your left hand for east and your right for south. Start with
two fists. Grant east. Leave your left hand open. Now grant south.

**How many open hands are you looking at?** Which line in the tests
would have caught that?

<details>
<summary>Check your prediction</summary>

Two. Both routes are open. Neither test caught it because each
one began with two fists. And you had time to read a whole sentence
between grants. The clicks could be a minute apart.

Keep the two original tests. Add a third that asks for south while east
is still green. Inspect both lamps immediately. Then swap the order.

</details>

## Should the tests still reset?

Keep it. You want each test to start in a known state. What’s missing
is a test that tells a longer story. Once that test fails, a harder
question follows. What other sequences did we forget?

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

Does checking the lamps prove that cars can never collide?
What information would you need before you could agree?

<details>
<summary>One missing fact</summary>

A car might still be crossing when its light turns red. The two
lamp values say nothing about occupancy. In [lesson 2](../lessons/02-mixed.md)
we will track which lanes are occupied. For now we will claim only that the
two signals never authorize entry together.

</details>

[Foundations](README.md) · [Next — draw the possible states](01-states.md)
