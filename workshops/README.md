# Six half-hour workshops

Open [index.html](index.html) locally. Choose **Sessions**, pick one topic,
and start the 30-minute clock when everyone has paper and a pen. Each session
stands alone. For a group new to formal methods, teach them in order.

| Session | First 15 minutes | Second 15 minutes | Related material |
| --- | --- | --- | --- |
| [01](index.html#1/1) | State machines and TLA+ | Draw the smallest conflict and repair both handlers | [One-way streets](../lessons/01-one-way.md) |
| [02](index.html#2/1) | Read a Lean 4 goal | Close three cases, break one and challenge a passing proof | [Worked proof](../solutions/01-grants.md) |
| [03](index.html#3/1) | Clearance and protected turns | Use a token to diagnose an early green and a bad phase plan | [Mixed](../lessons/02-mixed.md) and [two-way](../lessons/03-two-way.md) |
| [04](index.html#4/1) | Safety and eventual service | Circle a repeating loop and remove a promise | [Fairness](../lessons/05-service.md) |
| [05](index.html#5/1) | Trace replay | Identify the first wrong update and design a regression | [Trace validation](../lessons/06-replay.md) |
| [06](index.html#6/1) | Seat ownership and request identity | Race two requests, lose a reply and replay a cancellation | [Last seat](../lessons/07-last-seat.md) and [retries](../lessons/08-retries.md) |

## Connect the workshops

Before session 1, have each pair name an allowed and a forbidden outcome.
Before session 2, run the [all-red prediction](../foundations/challenge.md).
During session 5, compare the record with the actual coin on the board.
At the end, exchange a trace with another pair and reproduce the failure.
Use the [course sheet](../lessons/course.md) for the full investigation.

## Let the next frame tell the story

Pause after East turns green. Predict both colors before stepping
again. Try the same two clicks with a long pause. If both lights still
turn green, what does that tell you about the timing?

Four cards, two coins and two copies of a departure message are enough
for the later experiments. Leave a coin in the crossing when the lights
turn red. In session 5, label the coins 1 and 2 and replay the departure
for car 1 after car 2 enters. In session 6, replay the cancellation for
key 1 after key 2 takes the seat. Which check protects both systems?

The [practice sheet](../papers/practice.html) works as a follow-up.
Keep the answer page separate. Which prediction changed after the replay?

## Present

- Use the moon or sun control to switch between a bright room and a dark
  room. The choice stays in effect as you change slides and sessions.
- The one-way illustration shows the permissions at each step. Read the
  STOP and GO labels beside the lights. The cars identify the approaches
  and stay still. A cross marks a conflict.
- In workshop 3, track the yellow car after Close. Then follow the protected
  left from the west approach to the north exit. In workshop 5 compare the
  ID on the car with the controller record after every message. In workshop 6
  compare the name on B3 with the two confirmations below it.
- **M** opens the session picker. Selecting a session resets the clock.
  Use **F** for fullscreen where supported. **Esc** closes a dialog.
- Advance with **→** or Page Down. Return with **←** or Page Up.
  Press **S** to advance a scene, then replay it. Ask for the
  next state before each step. A blocked attempt leaves the state unchanged.
- **N** opens notes and source links **on the shared screen**. Preview them
  before presenting or use a second device. **R** reveals or hides a practice
  answer. Moving to another slide hides the answer.
- The footer shows the planned minutes from the start. The countdown pauses
  on click and changes color at 15 minutes remaining. Use ↺ to reset it.
  Slides advance manually. Move to slide 5 at minute 15 and finish at minute 30.

| Minutes | Facilitator move |
| --- | --- |
| 00–02 | Ask for a prediction and a reason. |
| 02–06 | Introduce one representation of the problem. |
| 06–10 | Walk through a rule. |
| 10–15 | Explain what the check establishes and where it stops. |
| 15–19 | Draw the failure one frame at a time. |
| 19–24 | Circle the first wrong frame. Trace the step that produced it. |
| 24–28 | Alter the rule or the claim and compare outcomes. |
| 28–30 | Collect one individual answer. Save longer questions for the lab. |

The slides illustrate selected executions. Run the [course checks](../README.md#run-the-exercises)
separately for TLC and Lean evidence. The speaker notes credit the teaching
sources, with adaptation details in [References](../REFERENCES.md).

To check the slides, use the [browser test setup](../labs/README.md#optional-browser-regression)
and run `NODE_PATH="$tools/node_modules" CHROME_BIN=/usr/bin/google-chrome node tests/workshops.cjs`.

## Reproduce the figures

The workshops and labs share [the scene renderer](scenes.js). The overhead
illustrations provide the street or seating layout. The renderer draws
permissions, vehicle positions, records and confirmations from the displayed
state. The scenes are teaching illustrations of the models.

With the same browser test setup, run `node tests/scenes.cjs` with `NODE_PATH`
and `CHROME_BIN` set as above. Run `node scripts/render-scenes.cjs` with the
same environment to refresh the [lesson and paper figures](../diagrams/scenes/).
Check them against the trace before publishing.

## Rebuild the offline styles

Keep the entire `workshops` directory together. The presentation
uses [Tailwind CSS](https://tailwindcss.com/) under its
[MIT license](TAILWIND-LICENSE.txt). No build or network is needed to present.
After editing the Tailwind classes or `theme.css`, run from the repository root
with Node.js 22 and npm.

```sh
build=$(mktemp -d)
npm install --prefix "$build" --ignore-scripts --no-audit --no-fund tailwindcss@4.1.18 @tailwindcss/cli@4.1.18
cp workshops/index.html workshops/theme.css "$build/"
"$build/node_modules/.bin/tailwindcss" -i "$build/theme.css" -o workshops/slides.css --minify
```
