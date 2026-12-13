# F6 · The grant that did nothing

Mara sends you two screenshots of the simulator. You reply, “You sent
the same one twice.”

“Look at the timestamps.”

In the first picture the yellow car is waiting. In the second it’s
still waiting. Between the two, the controller logged an east grant.
Every check for conflicting greens passed.

![One-way crossing. The yellow car faces east, the blue car faces south and both signals say STOP.](../diagrams/scenes/start.jpg)

**Which would you distrust first, the pictures, the log or the check?**
Write that down. Here’s a possible reconstruction.

```mermaid
sequenceDiagram
    participant C as Controller
    participant L as Lamps
    participant M as Conflict monitor
    L->>M: East red, south red
    C->>L: Grant east
    L->>M: East red, south red
    M-->>C: No conflicting greens
```

All three can be right. The monitor asks whether both lamps are green
together. Two red lamps give it nothing to complain about.

**This part really happened.** While reviewing the
[grant exercise](../exercises/Grants.lean), we changed the result of
`grantEast` to all red. Our safety proof still passed. Read the theorem
and try to find a word in it that promises the yellow car can go.

If you can’t find one, you’ve found the problem. Let’s add that
promise and see whether the very same bug survives.

## Keep the bug and change the question

Trace **one** east grant from all red. Stop before another grant or a
clear. The [TLA+ model](../models/tla/GrantEffect.tla) records a new fact,
`issued`. It starts false and becomes true when the grant happens.
Without that bit, a failed grant looks exactly like waiting.

| Observation | `issued` | `green` | No conflict? | East grant worked? |
| --- | --- | --- | --- | --- |
| Before the grant | `FALSE` | `{}` | Yes | No grant to judge yet |
| After the faulty grant | `TRUE` | `{}` | Yes | **No** |
| After a repaired grant, in a separate run | `TRUE` | `{"East"}` | Yes | Yes |

The original rule forbids both greens. Add a second rule about what
the grant **does**.

```tla
EastGrantWorks == issued => green = {"East"}
```

Read `=>` as “implies.” When the grant has happened, the set must
contain east alone. In this
small model, `Hold` preserves the observation after the grant. In the
full controller a later `Clear` can legitimately turn east red again.
There we would check the immediate result of the grant.

## Replay the experiment

You can read the results below without installing anything. To reproduce
them, follow the [full setup](../README.md#run-the-exercises) and run
these commands at the repository root. This runs the experiment alongside
the first intersection lab. Your practice files stay untouched.

```sh
lab=$(mktemp -d)
python3 scripts/check.py --lesson 1 --evidence "$lab/run"
cat "$lab/run/lesson-1/AllRedEffect.tlc.log"
cat "$lab/run/lesson-1/AllRedEffect.lean.log"
```

| TLC configuration | Grant | What TLC checks | Result |
| --- | --- | --- | --- |
| [AllRedSafety](../models/tla/AllRedSafety.cfg) | Stuck red | No conflicting greens | Pass, two distinct states |
| [AllRedEffect](../models/tla/AllRedEffect.cfg) | Same fault | Also check the grant result | `EastGrantWorks` fails at state 2 |
| [GrantEffect](../models/tla/GrantEffect.cfg) | Repaired | Both rules | Pass, two distinct states |

Here are the two observations in the failed trace, with source locations
omitted.

```text
State 1: <Initial predicate>
/\ green = {}
/\ issued = FALSE

State 2: <GrantEast>
/\ green = {}
/\ issued = TRUE
```

Underline the field that changes and circle the one that should have
changed too. Two states alone tell you very little.
The faulty and repaired runs have the same count. This small experiment
isolates the east grant, so it cannot produce two greens. The
[one-way lab](../lessons/01-one-way.md) includes both directions and
shows the conflict check catching a real overlap in the model.

## Ask Lean for the promised transition

The [worked proof](../solutions/01-grants.md) covers every kind of step.
Its conclusion, `Safe t`, holds for two red lamps. The checker builds
`AllRedSafety.lean` by changing only the destination of the east grant
in the solved exercise. Lean still accepts `step_safe`.

The next line asks for evidence of an exact transition. Read each pair
as `⟨east, south⟩`, where `true` means green. The name after `:=` supplies
the constructor whose type Lean must check.

```lean
theorem east_grant : Step ⟨false, false⟩ ⟨true, false⟩ := Step.grantEast
```

The checker appends that line to both versions. In `AllRedEffect.lean`,
Lean reports a type mismatch. Compare the second pair on each line.

```text
Actual     all red → ⟨false, false⟩
Expected   all red → ⟨true,  false⟩
```

In `GrantEffect.lean`, the original grant supplies exactly the required
evidence. The checker succeeds only when the intended failure appears
and the repaired version passes. See the generated files beside the logs.

## What remains open?

Both rules are **safety properties**. A single bad observation can refute
either one. Neither promises that a waiting driver eventually gets a
grant. A controller that never issues a grant could satisfy both.
Eventual service is a **liveness** question. To study it we would need
to model requests, scheduling and when the controller must act.

**Try it.** A tester requests east and immediately reads two red lamps.
Is that enough to report this bug? Design a test that distinguishes the
fault from a request still waiting its turn.

<details>
<summary>Compare a possible test</summary>

Start at all red. Request east. Observe the controller accepting and
issuing the grant. Read both lamps at the end of that step, before a
clear. Assert east green and south red. If no grant ever arrives, record
a separate service problem under an agreed waiting policy. A request
alone provides no evidence that the grant occurred.

</details>

[Previous — Lean](05-lean.md) · [Foundations](README.md) · [Start the hands-on lessons](../lessons/00-start-here.md) · [One-way lab](../lessons/01-one-way.md)
