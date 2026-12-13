# 8. The ticket exists. The response disappeared.

Rewind to the booking screen. Ana taps Confirm. The spinner turns.
And turns. A message asks her to try again.

Would you tap it? What if you’d just paid for four tickets? Keep the
model to one seat, B3, and write down what you’d want to know before
risking a second click.

Behind the scenes the cinema issued Ana’s ticket. The reply got lost.
Her browser retries. Later she cancels, Ben books B3 and an old copy
of Ana’s cancellation arrives. How many tickets did we issue for Ana?
Whose name should be on the seat now?

Malcolm Featonby's [Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/)
inspired the request identity and delayed-message exercises. Here one
unique reservation key names one buyer's intent for a single seat.
A retry carries the original key. A new attempt after expiry needs a
fresh key.

## Round 4 · Give the seat a temporary owner

```mermaid
stateDiagram-v2
    [*] --> Free
    Free --> Held: Hold with a fresh key
    Held --> Free: Expire this unconfirmed hold
    Held --> Sold: Commit and record receipt
    Sold --> Sold: Retry returns prior receipt
    Sold --> Free: Cancel this sale
```

Draw a line through changes that refer to an old key. In particular,
what happens when an expiry timer fires after a successful sale?
An expiry may release an unconfirmed hold only. We model the expiry
event directly. No clock or timer delivery guarantee is assumed.

## Round 5 · Lose the response

![The ledger lists Ana for B3 with one confirmed ticket.](../diagrams/scenes/ticket.jpg)

Cover the ledger. From Ana’s side of the screen, can you distinguish
a lost reply from a request that never reached the cinema? Uncover it.
Which piece of evidence should the service give her on the next try?

```mermaid
sequenceDiagram
    participant A as Ana
    participant S as Booking service
    participant L as Ticket ledger
    A->>S: Confirm key 1
    S->>L: Commit ticket and receipt for key 1
    S--xA: Reply lost
    A->>S: Retry key 1
    S->>L: Look up key 1
    L-->>S: Original receipt
    S-->>A: Same receipt
```

An **idempotent** confirmation makes repeating the same request safe
for the ticket count. The first commit issues the ticket. `Retry`
represents the first repeated request that obtains a reply. Between
these events the buyer lacks a response, even though the service has
already committed. We abstract the transport and any earlier lost replies.

## Round 6 · Count effects

A set of names cannot distinguish two tickets issued to Ana. The
[booking model](../models/tla/Booking.tla) uses a count for each key
instead. `AtMostOnce` limits that count to one. A service that always
refuses to issue tickets could still pass. Which positive check from
[the all-red experiment](../foundations/06-all-red.md) would you adapt?

Inspect [Booking.lean](../models/lean/Booking.lean). `first_issue`
checks the first effect. `retry_once` says applying the issuing rule
twice gives the same count as applying it once. The checker changes
the rule to increment an existing count. Try the proof by hand
starting at zero. Which side now equals two?

## Round 7 · Cancel out of order

Mara puts a scrap of paper on your desk. “Car 1 left.” You thought
you were done with the intersection. Which booking is car 2?

Use two paper keys. Play `Hold(1) → Commit(1) → Cancel(1) → Hold(2)`.
Now deliver `Cancel(1)` again. The active key and the set of released
keys serve different purposes. The first records the current owner.
The second lets `KeepCurrent` ask whether a reservation that has never
been released still owns the seat.

<details>
<summary>Diagnose the late cancellation</summary>

A handler that clears by seat loses Ben's hold on the second cancellation.
Only key 1 has been released. Key 2 must still be active. Compare this
with [a stale vehicle departure](06-replay.md). Lean's `old_cancel`
proves the same local argument for distinct natural-number keys.

</details>

Run from the repository root after [setup](../README.md#run-the-exercises).

```sh
lab=$(mktemp -d)
python3 scripts/check.py --lesson 8 --evidence "$lab/run"
cat "$lab/run/lesson-8/BookingDuplicate.tlc.log"
cat "$lab/run/lesson-8/BookingStale.tlc.log"
cat "$lab/run/lesson-8/runtime.log"
```

| Configuration | What to find |
| --- | --- |
| [Duplicate](../models/tla/BookingDuplicate.cfg) | State 4, the retry creates ticket number two for the same key |
| [Stale](../models/tla/BookingStale.cfg) | State 6, a cancellation for key 1 removes key 2 |
| [Fixed](../models/tla/BookingFixed.cfg) | Both rules hold across 25 reachable states for two keys |

## Round 8 · Split the service

[The Python example](../examples/booking.py) treats each method as
one atomic action. [Its tests](../tests/test_booking.py) check lost
replies, expiration, late delivery and a request reusing a key with
a different buyer. A historical receipt records a past purchase.
Looking it up never restores a canceled booking. The fixed TLA+ model
assumes a key already identifies its owner. The buyer mismatch check
exists at the Python boundary.

**Design challenge.** Move ticket printing to another service. Let it
print a ticket and crash before recording that key 1 was processed.
Draw the retry. Which earlier atomicity assumption did you lose?
Where must you deduplicate to prevent a second physical ticket?

<details>
<summary>Review the boundary</summary>

Delivery of a print command and the physical effect are separate.
If the printer can durably identify a completed job by key, it can
answer a retry with that job's outcome. If it cannot determine whether
a sheet was printed, the booking ledger alone cannot settle the question.
Model the uncertain outcome and a reconciliation step. The checked
two-key example assumes atomic commits and makes no distributed or
crash-recovery guarantee.

</details>

[Last seat](07-last-seat.md) · [References](../REFERENCES.md) · [Course](../README.md) · [Next — independent project](09-graduation.md)
