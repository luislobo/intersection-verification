# Can a passing checker miss a car?

First complete the [offline challenge](../lessons/04-capstone.md#change-one-fact).
This optional extension packages the same three TLC outcomes with independently
specified examples and compares two implementations. It adds no second model checker.

Replay lesson 6. Vehicle 2 is still in the crossing. A duplicate message from
vehicle 1 arrives. Which fact should the safety invariant trust, the controller's
empty record or the occupied road?

Predict the three outcomes before running the experiment.

| Controller model | What the invariant checks | Expected TLC result |
| --- | --- | --- |
| Match the vehicle ID | Physical occupancy | 17 distinct states, safe within the model |
| Clear on any departure | Physical occupancy | Unsafe green at state 8 |
| Clear on any departure | Recorded occupancy | 20 distinct states, misleading pass |

The last two runs differ only in the invariant. Read states 6 through 8 in the
counterexample. The record changes from 2 to 0 while the road still holds 2.
Checking only the record hides the failure. The contract requires all three
outcomes, including the wrong rule's misleading pass.

## Run the experiment

Start in the repository root on Linux x64 with the [lesson tools](../README.md#run-the-exercises),
including Lean 4.19.0 and TLA2TOOLS_JAR for 1.7.4. Use Node 24.3 or later in the
24.x series, npm, Git, curl, Python with venv and network access.

```sh
export DEPARTURE_LOG_DIR="$(mktemp -d)"
scripts/check-pdd.sh > "$DEPARTURE_LOG_DIR/result.json"
head -n 9 "$DEPARTURE_LOG_DIR/fault.log"
```

Use a new directory for each run. The [runner](../scripts/check-pdd.sh)
checks the Linux archive digest for [PDD Kit 0.0.18](https://github.com/githubnext/pdd-kit/releases/tag/0.0.18)
and the TLC JAR. It installs the kit and a pinned Conformance revision in a
temporary directory, runs the checks and removes that directory. Set
`PDD_KIT_ARCHIVE` to an existing release tarball to reuse it. No agent setup
or global package installation is needed. The usual lessons still run offline
with their existing tools. CI includes the receipt, revision and TLC logs in
the verification-evidence artifact. When verification fails, the runner
still forwards the verifier's JSON to result.json and returns its failure
status. Setup failures before verification can leave the file empty.

## Read the evidence

- [Four independent examples](departure.csv) compare Python and Lean on
  matching and mismatched IDs. Zero means empty. The generated check uses
  seed 42 and 1,000 pairs in 1 through 10,000. A mismatch reports its input.
- Lean checks preservation and release for the departure function. The
  generated pairs sample Python behavior. A proof of Python equivalence
  would require a separate argument.
- The simulator supplies physical occupancy. Its deliberately broken
  controller loses the occupant at row 7 and advances at row 8. The correct
  controller still advances after the matching release. The existing
  lesson 6 replay checks the ordered controller trace against the model.
- PDD Kit runs the same TLC engine used by the course. These are three
  configurations of one checker. The model assumes a single occupied slot
  and distinct IDs during a handoff. No sensor, deployment or eventual
  service guarantee follows.

When changing a rule, keep the examples independent, challenge one clause
at a time and retain a nearby success. Review the [contract](../departure.contract.json)
and raw logs together. A tool error or incomplete exploration cannot stand
in for an expected counterexample.
