# 7. One seat, two confirmations

The trailers have started. Ana squeezes past six people, finds row B
and apologizes to Ben.

“I think you’re in my seat.”

Ben turns the brightness up on his phone. B3. Ana holds her screen
next to his. Same film, same time, same seat.

Imagine you’re the developer on call. The usher wants to know who to
move. You look up B3. There’s only one name in the database. Before you
tell Ana she must have made a mistake, what else would you ask to see?

![Seat B3 shows Ben as owner. Ana and Ben both have confirmations for B3.](../diagrams/scenes/cinema.jpg)

Remember the two red lights? A single photograph couldn’t tell us
whether the controller had made a promise. A database row can have
the same blind spot.

## Round 1 · One customer

Open [The last seat](../labs/cinema.html) from your local checkout.
Read and claim as Ana. Then read as Ben. What did the second customer
actually see? Switch roles and repeat. Both tests should pass.

## Round 2 · Two customers

Reset. Use **Trust the earlier read**. Take both reads before either
claim. Predict the database value and the list of confirmations.
Now let Ana claim first and Ben second.

<details>
<summary>Follow the failed sale</summary>

```mermaid
sequenceDiagram
    participant A as Ana
    participant D as Seat B3
    participant B as Ben
    A->>D: Read
    D-->>A: Free
    B->>D: Read
    D-->>B: Free
    A->>D: Claim
    D-->>A: Confirmed
    B->>D: Claim from old read
    D-->>B: Confirmed
```

The second write replaces Ana in the row. It cannot take back the
confirmation she already received. One owner field can hide a broken
promise. Which observable would your regression test need to keep?

</details>

## Round 3 · Move the condition

[Prisma's cinema reservation example](https://www.prisma.io/docs/orm/v7/prisma-client/queries/transactions#scenario-reserving-a-seat-at-the-cinema)
inspired this race. Prisma uses a version check. Nobody gives up a seat
during our first sale, so we can use a simpler rule.

Choose **Check and claim atomically**. Replay the race. A claim now
succeeds only when the seat is still free at the moment of the write.
Send a confirmation only if that write succeeded. Two separate
operations, even if very close in time, leave room for another buyer.

Read the [TLA+ specification](../models/tla/LastSeat.tla).
`readFree` records who saw an empty seat. `confirmed` remembers whom
we told. `done` records finished buyers. In the starting state all
three sets are empty. Each buyer tries once.

```sh
lab=$(mktemp -d)
python3 scripts/check.py --lesson 7 --evidence "$lab/run"
cat "$lab/run/lesson-7/SeatBlind.tlc.log"
```

| Configuration | What it asks | Evidence |
| --- | --- | --- |
| [SeatWeak](../models/tla/SeatWeak.cfg) | Is the owner field empty or a buyer's name? | Passes in 12 states, even with blind writes |
| [SeatBlind](../models/tla/SeatBlind.cfg) | Did more than one buyer get a confirmation? | Both names appear at state 5 |
| [SeatAtomic](../models/tla/SeatAtomic.cfg) | At most one winner, and exactly one when both finish? | Passes in 10 states |

**Lean exercise.** Open [LastSeat.lean](../models/lean/LastSeat.lean).
A result is a pair of the new owner and a Boolean indicating whether
to issue a confirmation. Hide the proofs. Write what `claim (some a) b`
must return, including when the names match. Which branch makes this true?

<details>
<summary>Compare the proof and the guarantee</summary>

`(some a, false)` preserves the original owner and issues no new
confirmation. `simp [claim]` reduces the occupied branch for arbitrary
names. The checker replaces the guard with `false` and requires the
second proof to fail. This argument assumes an atomic operation.
It cannot make separate database reads and writes atomic.

</details>

## Try all orders

Write A for Ana's next action and B for Ben's. Try AABB, ABAB, ABBA,
BAAB, BABA and BBAA. Skip a claim when the customer already saw a taken
seat. Blind writes produce four conflicts. Atomic claims produce zero.
These counts describe six test orders, not real-world probabilities.

**Next complication.** What if the customer received no response?
The set of confirmed names loses information about duplicate tickets
issued to the same person. Which new fact should we remember?

[References](../REFERENCES.md) · [Course](../README.md) · [Next — retries](08-retries.md)
