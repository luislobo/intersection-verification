# 4. Capstone. Prove a change and explain the evidence

Label two coins 1 and 2. Put car 1 inside the crossing. Slide car 1
off the board, then deliver its departure message. Put car 2 in the
same lane. Turn the lights red.

Deliver the exact same departure message for car 1 again.

**What just left the intersection?** If you reached for the second
coin, you’ve reproduced the bug. The sensor can send a message twice,
or a perfectly accurate message can arrive late.

Use the two-way intersection from lesson 3. Your job is to keep that
second coin visible to the controller. Follow the bad message through
a drawing, an execution trace, a proof and a test.

## Build the exercise

![The East and South signals are red. Car 2 is inside and the controller still records ID 2.](../diagrams/scenes/handoff.jpg)

Only the two movements relevant to the delayed message are shown. What should change when a second departure for car 1 arrives?

1. Draw a sequence where the first eastbound vehicle leaves, a second eastbound vehicle enters, and the old departure arrives again. Mark when the next conflicting green would become available.
2. Extend the state machine to distinguish successive occupants of the same movement. Give each tracked arrival an identifier. An exit message clears a slot only when its identifier matches the current occupant.
3. Add a bounded TLA+ configuration with two distinct eastbound IDs and at most one retained stale exit message. Check that a conflicting green cannot open while a vehicle remains inside. Keep the message and physical occupancy as separate state so the invariant can expose a false clear.
4. Add a broken variant that clears by movement alone. Record the first violating trace. Restore the identifier check and rerun TLC.
5. Keep the movement-only bug. Change only the safety rule to consult the controller record instead of the road. Predict the outcome. Run the offline check below. Restore the original invariant and explain which observer can expose the fault.
6. In Lean, express the state needed for the same hazard. Prove that processing a mismatched exit keeps the current occupant. Check what happens to that theorem when you remove the match.
7. Write an implementation test scenario that sends the stale exit after the second entry. Observe that the second occupant remains and the conflicting green stays closed.

## Change one fact

With the [exercise tools](../README.md#run-the-exercises) installed, run from the repository root.

~~~sh
lab=$(mktemp -d)
python3 scripts/check.py --lesson 4 --evidence "$lab/run"
cd "$lab/run/lesson-4"
~~~

Compare `StaleDeparture.tlc.log`, `StaleDepartureBroken.tlc.log` and
`RecordedOnly.tlc.log` in that order. The last two runs keep the same
broken transition. Mark the physical and recorded occupants at states 6,
7 and 8 of the failing trace. Which column would hide the unsafe advance?

<details>
<summary>Check your prediction</summary>

The original rule passes for 17 states on the corrected controller. The stale
message clears the record at state 7 and a conflicting green appears at 8.
Vehicle 2 is still inside. Checking the record hides the problem across 20
states. The checker changes only a copy and uses the original rule for the course.

</details>

## Assess your result

| Evidence | What to look for |
| --- | --- |
| Counterexample | The stale departure refers to the old ID, the new vehicle is physically present, and the conflicting green opens |
| Weakened rule | Same controller, different observation, misleading pass. Explain why the road is authoritative. |
| Corrected transition | The stale departure leaves the new vehicle recorded and keeps the conflicting green closed |
| Lean theorem | The assumptions can hold for different old and current IDs. The negative control reaches the case the theorem describes |
| Runtime test plan | The assertions refer to observable signal and occupancy behavior after the stale event |

**Replay the order TLC found.** Pause at the duplicate message.
Which line of your Lean theorem explains why the record for car 2
should survive? Where would your test catch a mistaken removal?

The same issue appears in systems that retry work or process callbacks. A stale completion can clear work owned by a newer attempt. Identify what plays the roles of occupant, slot, and stale message in one system you maintain. [The Agentic Engineering retry example](https://github.com/luislobo/agentic-engineering/pull/4)

[Lesson 3](03-two-way.md) · [Facilitator notes](../FACILITATOR.md) · [Next — service](05-service.md)
