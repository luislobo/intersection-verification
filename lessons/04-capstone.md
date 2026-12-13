# 4. Capstone. Prove a change and explain the evidence

**Goal.** Carry a new failure through the state machine, counterexample, proof, and test plan.

Use the two-way intersection from lesson 3. Suppose the controller learns that a vehicle left through a message that can arrive twice or arrive late. A stale message from the previous vehicle must never clear the slot for a vehicle currently inside.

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

**Debrief.** The state machine made a delayed message representable. TLC gave a concrete failing event order. Lean checked the local rule that survives every mismatched exit under its stated assumptions. The runtime test plan maps the problem to an actual event boundary.

The same issue appears in systems that retry work or process callbacks. A stale completion can clear work owned by a newer attempt. Identify what plays the roles of occupant, slot, and stale message in one system you maintain. [The Agentic Engineering retry example](https://github.com/luislobo/agentic-engineering/pull/4)

[Lesson 3](03-two-way.md) · [Facilitator notes](../FACILITATOR.md) · [Next — service](05-service.md)
