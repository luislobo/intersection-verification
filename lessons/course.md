# One crossing, ten decisions

Keep a single sheet of evidence. At each stop make a prediction before you
open the solution. The numbered labs are reusable exercises. The sequence
below is the path through them.

## I. Define and specify

**1. Define.** In [two passing tests](../foundations/00-why.md), identify who
relies on a green signal and what the controller promises. Name one thing the
simulation cannot establish about a real road.

**2. Specify.** Write one successful grant and one request that must be blocked.
Keep the starting state and inputs explicit. Record the expected outcome before
looking at the handler. Which test would catch a controller that stays red?

## II. Model

**3. Model.** Draw [the four cards](../foundations/01-states.md), then
[express the invariant](../foundations/02-logic.md). Label the events, guards
and updates. On [a mixed road](02-mixed.md) put a token inside the crossing.
Change the lamp to red. Decide whether the token should disappear. Add its
location to your state. Revisit the diagram for [protected turns](03-two-way.md).

## III. Challenge

**4. Challenge.** Read the [TLA+ actions](../foundations/03-tla.md) and
[TLC trace](../foundations/04-tlc.md). Try [the all-red prediction](../foundations/challenge.md).
Hold the failed grant fixed and drop the requirement that east actually turns
green. Which check can still pass? Restore the requirement. In the [service
lab](05-service.md), distinguish a successful grant from eventual service.

## IV. Prove

**5. Prove.** [Read the goal](../foundations/05-lean.md), try the
[snapshot starter](00-start-here.md), then the [grant proof](01-one-way.md).
Break a branch and identify the failed case. Use [the all-red experiment](../foundations/06-all-red.md)
to explain why the original theorem could be true while a customer still waits.

## V. Connect, implement and verify

Restart at step 1 for the [capstone](04-capstone.md). Predict what happens
when vehicle 1's old message arrives during vehicle 2's turn. Run the
[offline checker](../README.md#run-the-exercises) and stop at each log.

**6. Connect.** Fill this row by hand before opening the [replay](06-replay.md).

| Rule ID | Input and physical observation | Controller effect | Regression assertion | Proof assumption |
| --- | --- | --- | --- | --- |
| departure | Duplicate message for 1 while 2 is inside | | | |

**7. Implement.** Use [the replay test](../tests/test_replay.py) and
[controller](../examples/stale_departure.py) in a disposable copy. Replace
the controller in the valid-trace test with the supplied faulty class
`MovementOnly`. Run `python3 -m unittest discover -s tests -p test_replay.py`.
Read the first failure. Compare the last two fields (record, road) at row 7.
Explain the missing identity check and restore the correct handler. Verify the matching release still makes progress.

**8. Verify.** Replay the complete valid and faulty sequences. Record the
first illegal update and the later hazardous signal separately. Explain why
a delayed but valid message can leave two columns temporarily different.
The [optional extension](../verification/README.md) runs the same checker
through PDD Kit and compares additional Python and Lean inputs.

**9. Authenticate.** Mark your run as local and record revision, command,
versions and bounds. If a partner supplies a saved report, identify its source
and run before relying on it. Replay it against the expected inputs. If policy
requires authenticated origin, check the signed evidence against independently
trusted workflow and revision information or record the missing evidence.
Signing is optional in this class.

**10. Review and deliver.** Give your partner only the incident report,
commands and expected observations. Have them change one message ID, predict
the outcome and repeat the checks. Explain what remains unknown about sensors
and timing. A change to a rule sends you back to the examples and invalidates
the previous review.

## Transfer the method

| Exercise | Hold fixed | Change one thing | What should expose the fault? |
| --- | --- | --- | --- |
| [One-way](01-one-way.md) | Two grants | Remove Reset | Both lamps become green |
| [Mixed](02-mixed.md) | Red lamps | Leave a vehicle inside | Clearance guard |
| [Two-way](03-two-way.md) | Protected turn | Admit one incompatible movement | Conflict relation |
| [Cinema](07-last-seat.md) | One stored owner | Promise the seat twice | Two customer confirmations |
| [Retries](08-retries.md) | New seat owner | Replay the old cancellation | Ownership must survive |
| [Printer](09-graduation.md) | One active worker | Replay an old completion | Your independently defined acceptance promise |

Finish with [peer assessment](../FACILITATOR.md#graduation-review).
