# Facilitate the intersection training

Use this series with developers who have written tests and are new to formal methods. A suggested format is three 45-minute sessions, with the capstone as a follow-up exercise. Participants need Java, Lean 4, Python, and the TLA+ tools JAR for the labs.

| Session | Reading and lab | Ask participants to show |
| --- | --- | --- |
| 1 | [Course](lessons/course.md), [challenge](foundations/challenge.md) and [one-way](lessons/01-one-way.md) | Define two outcomes, find the failure, expose the weak rule and then prove a step |
| 2 | [Two-way × one-way](lessons/02-mixed.md) | Explain why a red signal and an empty crossing are two separate facts |
| 3 | [Two-way × two-way](lessons/03-two-way.md) | Identify which part of the proof stays useful when a new movement is added |
| Follow-up | [Capstone](lessons/04-capstone.md) and [replay](lessons/06-replay.md) | Contrast the two invariants, repair the handler, reproduce the evidence and exchange reviews |

For shorter meetings, use the [six 30-minute workshops](workshops/README.md).
The whiteboard activities need only a browser and paper. Schedule the
longer tool labs separately.

## Before the first lab

Offer [Foundations](foundations/README.md) as pre-reading or a separate
paper session. Keep the answers folded until each pair has made a
prediction. No tool installation is needed for the discussion.

1. Use four cards. Run both handlers in [F0](foundations/00-why.md).
   Draw the reachable cards with the shared guard in [F1](foundations/01-states.md).
   Translate a card into a set and a Boolean pair in [F2](foundations/02-logic.md).
2. Propose a transition. Check the three lines of `GrantSouth` in
   [F3](foundations/03-tla.md). Explain the last arrow in [F4](foundations/04-tlc.md).
3. [Predict which grant checks will pass](foundations/challenge.md). Identify the evidence above `⊢` and the claim to its right in
   [F5](foundations/05-lean.md). With both lights red in [F6](foundations/06-all-red.md),
   predict which checks will pass before showing any output.

For the optional live demonstration, run `python3 scripts/check.py --lesson 1`
with the [lab tools](README.md#run-the-exercises). Ask why adding the
`issued` flag matters. Can a photograph of two red lamps distinguish
waiting from a failed grant? Ask for three separate statements about
conflicts, grant effects and eventual service.

## First session walkthrough

- **First 10 minutes** — Ask for one permitted grant and one forbidden
  combination. Draw the four snapshots. Mark an initial state and trace a
  pair of clicks without Reset.
- **Next 10 minutes** — Find both grants in the broken TLC trace. Replace
  the controller with one that never turns green. Record which checks now
  pass and add a required grant effect.
- **Next 20 minutes** — Try the [snapshot](exercises/Snapshot.lean) and
  [grant](exercises/Grants.lean) starters in copies. Ask which branch
  repeats the first proof. Break the south grant and restore it. Reveal the
  [snapshot](solutions/00-snapshot.md) and [grant](solutions/01-grants.md)
  solutions after each attempt.
- **Last 5 minutes** — Ask each learner to show a successful rerun and
  explain the difference between an open goal, a false claim about one
  state and a reachable counterexample. Ask what an all-red photograph
  can tell us about vehicles still inside.

Use `lean practice/Snapshot.lean` and `lean practice/Grants.lean` to check
participants' copies. The Python checker verifies the published materials.
Before offering a hint, record the first confusing command or goal.

## Running the later labs

Have participants predict the failure before revealing the trace. Read the first and last states aloud, then ask which transition made the last state possible. Give them time to express the fix as a rule before they inspect the source.

Use the [worked capstone](solutions/04-stale-departure.md) after participants submit their own trace and rule. Run `python3 scripts/check.py --lesson 4` to replay the reference. Ask participants to find the first state where the controller reports an empty slot while a vehicle is still inside.

## What the failures teach

| Lab | Diagnosis | Improvement |
| --- | --- | --- |
| 0 | A proof of one snapshot says nothing about the next grant | Turn the other lamp green and check which claim becomes false |
| 1 | Independent grants can each succeed while a conflicting light is green | Use a shared grant rule. Grant only from all red |
| 2 | All red stops new entries while previously admitted traffic can remain inside | Track occupancy through `Close` and require an empty crossing at `Advance` |
| 3 | Waiting for clearance cannot make two incompatible movements safe to grant together | Inspect the phase plan as data and prove that every pair in each green group is compatible |
| Capstone | A departure identified only by movement can clear the wrong occupant | Match the departure to the current occupant's identity before clearing |

## Read a failed check

- **TLC prints an invariant violation.** Find the earliest bad state and inspect the preceding action. Ask whether the action represents a realistic event and whether the invariant describes the intended rule.
- **Lean leaves a goal open.** Read the theorem, the failing constructor case, and the local assumptions. A failed proof can expose a false transition rule, an insufficient hypothesis, or a tactic that needs more guidance. Use the counterexample or a concrete state to distinguish a design defect from a proof problem.
- **A deliberate fault passes.** Check whether the failing behavior can occur in the model and whether the asserted rule can observe it. A small mutation with an expected failure is evidence that the check can detect that specific defect.
- **The implementation fails the same scenario.** Compare the implementation's observed transition with the model. Repair the implementation when it breaks an agreed rule. Update the model and proof when the team agrees that the rule or assumptions were incomplete.

## Close the discussion

Give each participant a retry, cancellation, ownership handoff, or other concurrent workflow from their own work. Ask them to name one invariant and one failure sequence. They should be able to name what a small model can explore, what a checked proof would establish, and what still requires a real system test.

## Applied sessions

- **Lessons 5 and 6.** Count South grants and conflicts separately.
  In [lesson 5](lessons/05-service.md#can-a-broken-controller-pass),
  compare `StarveSouth.tlc.log` with `OmitSouth.tlc.log`. Both found four
  states. Which property changed? When did South last get a turn?
  In lesson 6, compare the normal lag in row 3 with the faulty update
  in row 7 before revealing the last signal change.
- **Lessons 7 and 8.** Run requests A and B against a single seat.
  Record each confirmation. Repeat with the last reply hidden.
  Distinguish two winning IDs from two tickets for the same ID.
  What should a late cancellation do?
- **Independent project.** Give learners the [printer brief](lessons/09-graduation.md)
  without the earlier answer sheets. Ask a peer to rerun the submission.

## Graduation review

| Ask the learner to show | Evidence that answers the question |
| --- | --- |
| Can a passing check miss the reported failure? | A concrete execution and a missing positive requirement |
| What changed first? | An annotated TLC counterexample with the triggering event |
| Why does the repaired step work? | A checked Lean theorem, its hypotheses and a meaningful rejected variant |
| Who might wait forever? | A possible infinite schedule or a progress check with justified assumptions |
| Does the code follow the design here? | A reproducible runtime failure and comparison with the model after repair |
| Can the fault hide behind a weaker rule? | A pair of runs with the same fault and only the rule changed |
| What is the origin of the evidence? | Exact revision and producer, what the reviewer reproduced and any authentication gap |
| Is this investigation reproducible? | Commands, recorded results, limitations and attributed sources |

If a student can only report a green check, ask them to remove a guard
and predict which check will change. Have them restore the guard and
run it again. Keep a note of the first instruction or symbol that
requires help during a beginner pilot.

[References and further resources](REFERENCES.md)
