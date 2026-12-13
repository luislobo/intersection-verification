# 4. Capstone. Prove a change and explain the evidence

Mara hands you two coins and a scrap of paper. On the paper she’s
written “Car 1 left.” You move car 1 off the board, put car 2 in the
same lane and turn the lights red.

She hands you a photocopy of the same message.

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
5. In Lean, express the state needed for the same hazard. Prove that processing a mismatched exit keeps the current occupant. Check what happens to that theorem when you remove the match.
6. Write an implementation test scenario that sends the stale exit after the second entry. Observe that the second occupant remains and the conflicting green stays closed.

## Assess your result

| Evidence | What to look for |
| --- | --- |
| Counterexample | The stale departure refers to the old ID, the new vehicle is physically present, and the conflicting green opens |
| Corrected transition | The stale departure leaves the new vehicle recorded and keeps the conflicting green closed |
| Lean theorem | The assumptions can hold for different old and current IDs. The negative control reaches the case the theorem describes |
| Runtime test plan | The assertions refer to observable signal and occupancy behavior after the stale event |

**Hand the two coins to a teammate.** Ask them to replay the order TLC
found. When they reach for car 2, point to the line of your Lean theorem
that says why the record should survive. Where would your implementation
test catch a mistaken removal?

The same issue appears in systems that retry work or process callbacks. A stale completion can clear work owned by a newer attempt. Identify what plays the roles of occupant, slot, and stale message in one system you maintain. [The Agentic Engineering retry example](https://github.com/luislobo/agentic-engineering/pull/4)

[Lesson 3](03-two-way.md) · [Facilitator notes](../FACILITATOR.md) · [Next — service](05-service.md)
