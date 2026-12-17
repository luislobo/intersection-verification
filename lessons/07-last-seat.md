# 7. One seat, two confirmations

The trailers have started. Two confirmations show the same film,
the same time and the same seat. Look up B3 in the database.
There’s only one booking ID. Where did the other one go?

![Seat B3 shows booking B. Both A and B have confirmations for B3.](../diagrams/scenes/cinema.jpg)

Remember the two red lights? A single photograph couldn’t tell us
whether the controller had made a promise. A database row can have
the same blind spot.

## Round 1 · One request at a time

Open [The last seat](../labs/cinema.html) from your local checkout.
Read and claim with request A. Then read with B. Does the second
request see an available seat? Reset and reverse the order.

## Round 2 · Two overlapping requests

Reset. Use **Trust the earlier read**. Take both reads before either
claim. Predict the database value and the list of confirmations.
Run claim A first, then claim B.

<details>
<summary>Follow the failed sale</summary>

```mermaid
sequenceDiagram
    participant A as Request A
    participant D as Seat B3
    participant B as Request B
    A->>D: Read
    D-->>A: Free
    B->>D: Read
    D-->>B: Free
    A->>D: Claim
    D-->>A: Confirmed
    B->>D: Claim from old read
    D-->>B: Confirmed
```

The second write replaces A with B in the row. It cannot take back
the confirmation already issued for A. One owner field can hide a broken
promise. Which observable would your regression test need to keep?

</details>

## Round 3 · Move the condition

[Prisma's cinema reservation example](https://www.prisma.io/docs/orm/v7/prisma-client/queries/transactions#scenario-reserving-a-seat-at-the-cinema)
inspired this race. Prisma uses a version check. A seat cannot be released
during our first sale, so we can use a simpler rule.

Choose **Check and claim atomically**. Replay the race. A claim now
succeeds only when the seat is still free at the moment of the write.
Send a confirmation only if that write succeeded. Two separate
operations, even if very close in time, leave room for another claim.

Read the [TLA+ specification](../models/tla/LastSeat.tla).
`readFree` tracks pending claims that saw a free seat. `confirmed`
tracks the IDs with confirmations. `done` tracks completed requests.
All three sets start empty. Each request tries once.

```sh
lab=$(mktemp -d)
python3 scripts/check.py --lesson 7 --evidence "$lab/run"
cat "$lab/run/lesson-7/SeatBlind.tlc.log"
```

| Configuration | What it asks | Evidence |
| --- | --- | --- |
| [SeatWeak](../models/tla/SeatWeak.cfg) | Is the owner field empty or a valid booking ID? | Passes in 12 states, even with blind writes |
| [SeatBlind](../models/tla/SeatBlind.cfg) | Did more than one booking ID get a confirmation? | Both IDs appear at state 5 |
| [SeatAtomic](../models/tla/SeatAtomic.cfg) | At most one winner, and exactly one when both finish? | Passes in 10 states |

**Lean exercise.** Open [LastSeat.lean](../models/lean/LastSeat.lean).
A result is a pair of the new owner and a Boolean indicating whether
to issue a confirmation. Hide the proofs. Write what `claim (some a) b`
must return, including when the IDs match. Which branch makes this true?

<details>
<summary>Compare the proof and the guarantee</summary>

`(some a, false)` preserves the original owner and issues no new
confirmation. `simp [claim]` reduces the occupied branch for arbitrary
IDs. The checker replaces the guard with `false` and requires the
second proof to fail. This argument assumes an atomic operation.
It cannot make separate database reads and writes atomic.

</details>

## Try all orders

Write A or B for the request taking each step. Try AABB, ABAB, ABBA,
BAAB, BABA and BBAA. Skip a claim when the read already showed a taken
seat. Blind writes produce four conflicts. Atomic claims produce zero.
These counts describe six test orders, not real-world probabilities.

**Next complication.** What if the reply gets lost? A set of IDs
can hide two tickets issued for the same ID. What should we count?

[References](../REFERENCES.md) · [Course](../README.md) · [Next — retries](08-retries.md)
