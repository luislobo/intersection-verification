# 0. Start with one guarantee

**Goal.** Describe a rule that a developer, a model checker, and a reviewer can all understand.

Imagine a crossing with two independently controlled lights. Each light behaves as designed in isolation. Now imagine that both controllers receive a request at the same moment. Write down the first state you would forbid.

A useful first rule is “Eastbound and southbound must never both have green.” It names observable state and says when the rule must hold. As the system grows, keep that discipline. “The intersection is safe” leaves the rule undefined.

| Evidence | Question to ask |
| --- | --- |
| State diagram | What can the controller remember, and which event changes it? |
| Sequence diagram | Who acts, and in which order? |
| TLA+ and TLC | Which reachable sequence breaks this rule within this model? |
| Lean 4 | Why does every allowed step preserve the rule under the stated assumptions? |
| Runtime regression test | Can the selected failure occur at the actual implementation boundary? |

## The lab routine

1. **Predict.** Read the road sketch and write a short event sequence that you think can violate the rule. Mark the first unsafe state.
2. **Observe.** Run the lesson checker. Read the broken TLC trace and the Lean error. Identify which values and proof assumptions changed.
3. **Diagnose.** Decide whether the failure belongs to a transition guard, missing state, or a bad compatibility rule. State the smallest change that prevents it.
4. **Recheck.** Run the corrected model and proof. Keep the broken version so a later edit can show that the check still detects the intended defect.
5. **Transfer.** Describe one test that could reproduce the original failure through a real controller or simulator interface.

Run commands from the repository root. Follow the setup in the README, then keep evidence for the first lab in a new directory.

```sh
python3 scripts/check.py --lesson 1 --evidence /tmp/intersection-lab-1
```

`lesson-1/OneWayBroken.tlc.log` holds the counterexample. `lesson-1/broken.lean.log` holds the failed proof case. The fixed logs let you compare what both tools report when the intended rule holds.

You are ready for the first lab when you can point to a state that violates your rule and say what evidence would count as a failure.

[Setup](../README.md#run-the-exercises) · [Lesson 1](01-one-way.md)
