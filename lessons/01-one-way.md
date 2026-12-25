# 1. One-way street × one-way street

Does the bug depend on two clicks arriving at the same time?
A long pause between clicks will settle that question.

Try the experiment. In [the crossing](../labs/index.html), choose
**Independent lamps**. Click **Grant east**. Take your hands off the
keyboard. Go get water if you like. When you come back, click
**Grant south**. Leave Clear alone.

[Stage 0](00-start-here.md) gave us four possible snapshots. Can we
keep the two single greens and the all-red start, and make the fourth
snapshot impossible to reach?

![East has permission to cross. South must wait.](../diagrams/scenes/east.jpg)

## Freeze the demo just before the second click

What can the South button see in this picture? If it checks only its
own light, it sees exactly what it saw at the start. Mark the one
extra fact you need. Then look for it in the rule below.

The controller starts with both signals red. A grant turns one light green. Returning to all red makes either grant available again.

Need a slower introduction? [F3](../foundations/03-tla.md) walks through
each symbol and [F4](../foundations/04-tlc.md) explains the trace.

TLA+ describes the controller as a sequence of states. The variable `green`
is the set of movements with permission to enter. `{}` means all red.
Read the south grant as a guard and an update. The unprimed value describes the current green set. The primed value belongs to the next state. In the fixed configuration, the guard requires an empty set.

```tla
GrantSouth ==
    /\ ("South" \notin green)
    /\ (Overlap \/ green = {})
    /\ green' = green \cup {"South"}
```

`/\` means “and” and `\/` means “or.” The first condition checks south's
own lamp. The second requires all red unless the `Overlap` switch is on.
The final line adds south to the set. Trace the fixed rule in the diagram.

```mermaid
stateDiagram-v2
    [*] --> AllRed
    AllRed --> EastGreen: GrantEast
    EastGreen --> AllRed: Clear
    AllRed --> SouthGreen: GrantSouth
    SouthGreen --> AllRed: Clear
```

```mermaid
sequenceDiagram
    participant C as Controller
    participant E as East signal
    participant S as South signal
    C->>E: Grant eastbound
    Note over S: South stays red
    C->>E: Clear
    C->>S: Grant southbound
    Note over E: East stays red
```

## Find the overlap

Predict which two grants will be enough to break the rule if each grant checks only its own lamp. Write down all three states before reading the trace.

TLC explores the states reachable under the actions in the TLA+ model.
The [fixed configuration](../models/tla/OneWay.cfg) has `Overlap = FALSE`.
The [broken one](../models/tla/OneWayBroken.cfg) sets it to `TRUE`.
Follow the [setup](../README.md#run-the-exercises) and run both in one go.
Use a new evidence directory each time.

```sh
lab=$(mktemp -d)
python3 scripts/check.py --lesson 1 --evidence "$lab/run"
cat "$lab/run/lesson-1/OneWayBroken.tlc.log"
```

Look for `Invariant NoConflictingGreen is violated`. Find the first state
with both directions in `green`. Work back one action. Which condition
should have stopped it? The checker succeeds when it reproduces the
expected failures and the corrected versions pass.

<details>
<summary>Compare your prediction with one shortest trace</summary>

| State | Event | TLA+ `green` | Lean `⟨east, south⟩` |
| --- | --- | --- | --- |
| 1 | Initialize | `{}` | `⟨false, false⟩` |
| 2 | `GrantEast` | `{"East"}` | `⟨true, false⟩` |
| 3 | `GrantSouth` | `{"East", "South"}` | `⟨true, true⟩` |

The second request sees its own lamp red and ignores the first grant.
The requests can arrive one after the other. No simultaneous event is
needed. Reversing the order also exposes the bug in the broken TLA+ model.

</details>

## Challenge the rule

Try a grant that leaves both lights red. Which promise did the overlap test
miss? [Predict the result](../foundations/challenge.md) before proving safety.

## Prove the next state is safe

Copy [Grants.lean](../exercises/Grants.lean) once, then edit the copy.

```sh
mkdir -p practice
cp -i exercises/Grants.lean practice/Grants.lean
lean practice/Grants.lean
```

Read the lines above `⊢` as facts you can use. The last line is the goal.

```text
s t : Lamps
step : Step s t
⊢ Safe t
```

`s` and `t` stand for the before and after snapshots. The lowercase `step`
is evidence that the controller was allowed to go from `s` to `t`.
The capitalized `Step` lists the three ways this can happen. Each line
starting with `|` is a constructor, one way to supply that evidence.

1. Replace `skip` with `cases step`. Run `lean practice/Grants.lean`.
   The goal splits into three. Write down which lamp is red in each.
   Which goal have you already solved in stage 0?
2. Change the line to `cases step with`. Add a line beginning
   `| grantEast =>` at the same indentation, followed by your snapshot
   tactic. Do the same for `grantSouth` and `clear s`. The extra `s`
   names the old state that `clear` accepts. Recheck until Lean is silent.
3. Keep your proof and replace only the `grantSouth` constructor with
   the faulty transition below. Predict which branch will fail.

```lean
  | grantSouth : Step ⟨true, false⟩ ⟨true, true⟩
```

Run `lean practice/Grants.lean` again. Match `case grantSouth` and
`⊢ False` to two adjacent rows in the trace. An unfinished proof after
`cases` still had work to do. Here the failing branch has **two green
lamps**, and TLC showed how to reach it. Restore the original constructor
and rerun Lean. [Compare your proof with the worked solution](../solutions/01-grants.md).

## Ten thousand moves later

How much of a log with ten thousand entries do you need to read to
explain why the last picture is safe? What if the log is empty?

The controller starts at all red. Every later reachable state has a last
step. You just proved that every allowed step ends in a safe state, so
knowing that last step is enough. Find these two cases in
[`no_conflicting_green`](../models/lean/OneWay.lean).

```mermaid
flowchart LR
    A[Both lamps start red] --> C[Every reachable state has a red lamp]
    B[Grant east, grant south, and clear each leave a red lamp] --> C
```

The models differ slightly. Lean permits `clear` at all red, which leaves
the lamps unchanged. TLA+ allows an unchanged state through `[Next]_green`.
The Lean fault isolates the east-then-south case. The broken TLA+ model allows
both orders, and TLC can stop at the first violation. Neither model
promises a bound on waiting time.

The same command also runs [the all-red experiment](../foundations/06-all-red.md).
It shows why a proof of `Safe t` alone could miss a grant that leaves
both lights red.

**Before moving on**, describe an implementation test that requests east
and then south before any clear. What should the signals show after each
request? Now imagine an eastbound vehicle still crossing after `Clear`.
Which fact is missing from both lamps?

[TLA+](../models/tla/OneWay.tla) · [Reachable states](../diagrams/reachable-states.md#1-one-way-streets) · [Next, vehicle clearance](02-mixed.md)
