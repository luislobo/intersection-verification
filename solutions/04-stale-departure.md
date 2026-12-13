# Worked capstone. Ignore a stale departure

Try the [capstone exercise](../lessons/04-capstone.md) first. The worked example follows two successive eastbound occupants through the handoff to a conflicting green.

## Predict the failure

Vehicle 1 leaves and the controller processes its departure. Vehicle 2 then enters. When the controller closes the eastbound phase, a duplicate departure for vehicle 1 arrives during all red. Predict what the controller records and whether it can open the next green.

```mermaid
sequenceDiagram
    participant V as Eastbound movement
    participant C as Controller
    participant G as Conflicting signal
    V->>C: Vehicle 1 enters
    V->>C: Vehicle 1 departs
    V->>C: Vehicle 2 enters
    Note over C,G: Eastbound closes and both lights are red
    V->>C: Duplicate departure for vehicle 1
    alt Clear by movement
        Note over C: Controller forgets vehicle 2
        C->>G: Open green while vehicle 2 remains inside
    else Match the occupant ID
        Note over C: Vehicle 2 remains recorded
        Note over G: Signal stays red
    end
```

## Model what the crossing and controller each know

The [TLA+ model](../models/tla/StaleDeparture.tla) keeps physical occupancy and the controller's recorded occupant in separate variables. Only a matching departure can clear the record. The model isolates one eastbound slot and the handoff to a conflicting phase from lesson 3. It admits at most two vehicles with distinct IDs and retains just the most recent physical departure for repeated delivery.

| Event | Guard | Effect |
| --- | --- | --- |
| `Enter` | Eastbound has green and both slots are empty | Set physical and recorded occupancy to the next vehicle ID |
| `Leave` | A vehicle is physically inside | Clear physical occupancy and retain the departing ID |
| `ReceiveDeparture` | A departure is available | Clear the recorded occupant if the IDs match |
| `Close` | Eastbound has green | Turn both signals red |
| `Advance` | Both signals are red and the recorded slot is empty | Open the conflicting green |

A real controller sees the record. TLC checks the safety rule against physical occupancy. The [fixed configuration](../models/tla/StaleDeparture.cfg) checks 17 reachable states. In the [broken configuration](../models/tla/StaleDepartureBroken.cfg), `ReceiveDeparture` clears by movement alone.

| Broken trace state | Event | Signal phase | Physical occupant | Recorded occupant | Retained departure |
| --- | --- | --- | --- | --- | --- |
| 1 | Start | East green | Empty | Empty | None |
| 2 | Enter 1 | East green | 1 | 1 | None |
| 3 | Leave 1 | East green | Empty | 1 | 1 |
| 4 | Deliver departure 1 | East green | Empty | Empty | 1 |
| 5 | Enter 2 | East green | 2 | 2 | 1 |
| 6 | Close | All red | 2 | 2 | 1 |
| 7 | Deliver departure 1 again | All red | 2 | Empty | 1 |
| 8 | Advance | Conflicting green | 2 | Empty | 1 |

The first divergence is the false clear at state 7. The safety invariant fails one transition later, when the conflicting green opens. With the ID check in place, receiving departure 1 in state 6 leaves the recorded occupant as 2, so the guard on `Advance` stays closed.

## Check the rule and replay the event order

The [Lean proof](../models/lean/StaleDeparture.lean) checks that processing a mismatched ID preserves any recorded occupant. It also checks that a matching ID clears the slot. Change the rule to clear whenever the slot is occupied and the mismatched-ID proof leaves a goal open. The theorem covers the local update. TLC checks the bounded event order leading to the unsafe signal.

The [Python regression](../tests/test_stale_departure.py) drives a [small controller](../examples/stale_departure.py) through the same event order. It asserts that the controller still records vehicle 2 and that requesting the next green leaves both signals red. A second test sends the matching departure and checks that the controller can advance.

```sh
python3 scripts/check.py --lesson 4 --evidence /path/to/new-directory
```

Inspect `StaleDepartureBroken.tlc.log` for the sequence, `broken.lean.log` for the failed proof, and `runtime.log` for the two controller tests. To see the regression catch the fault, temporarily replace the ID comparison in the Python example with a check for any occupant and run `python3 -m unittest discover -s tests -v`. The test reports an empty recorded slot and a conflicting green where it expected vehicle 2 and all red.

The example assumes unique IDs for successive occupants. It checks the simulated safety rule under a two-vehicle bound. Delays, eventual service, and deploying a traffic controller require separate models and evidence.

[Capstone exercise](../lessons/04-capstone.md) · [Facilitator notes](../FACILITATOR.md)
