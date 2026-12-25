# 9. Graduation project · A shared printer

The queue says **Accepted**. The output tray is empty.
A completion notice for an older job just arrived for the second
time. The new job has vanished. Yet the printer never ran two jobs
at once. How can a job vanish without breaking the one-job rule?

Model one library printer, two clients and a print server. Each client
can submit, cancel or retry a job. A worker process accepts one job
at a time. Completion notices can arrive late or twice. Replace the
worker without losing track of accepted jobs.

This is an independent assignment. Choose your own representation
and defend it. The earlier labs supply techniques. There is no reference
implementation to copy and no automatic pass from running the course suite.

## Define what Accepted promises

Write down what the system promises before drawing a diagram.

- What makes two submissions the same job? What if the pages change?
- What can a client observe after acceptance, cancellation and completion?
- When can a worker be replaced? Can a completion belong to its predecessor?
- Can a job wait forever? Which assumption would rule out that schedule?
- What can the server know about paper that has already left the printer?

Choose a boundary. For a first model, assume atomic changes to the
server's records. Treat physical output as an external observation.
Explain why the chosen boundary matters.

## Deliver an investigation

1. **State machine.** Draw the normal path and a second path with a late
   notice. Label states, event identities, guards and updates. Show how
   both clients observe the result.
2. **A counterexample.** Model two job IDs, two worker attempts and at
   most one retained old completion. Give TLC a faulty and a corrected
   configuration. Include a negative safety rule, a positive effect
   and a progress claim. Explain any fairness assumption. Mark the
   earliest wrong transition in the failing trace.
   Keep the fault and weaken one decisive clause. Show how the wrong rule
   accepts the bad execution. Keep a nearby success and restore the clause.
3. **A checked argument.** In Lean, prove one transition preserves a
   named obligation. Explain the hypotheses in everyday language.
   Change one rule, keep the theorem and show why the proof fails.
4. **An implementation boundary.** Implement the smallest executable
   scenario that reproduces the report. Save event IDs, outcomes and
   observed states. Replay a good and a bad trace or explain where
   the implementation and model first disagree using a row-by-row table.
5. **A handoff.** Include commands, revision, versions, evidence and limits.
   Distinguish a run you reproduced from an unsigned report someone supplied.
   Explain what evidence would tie a shared report to its producer. Add a
   references section with the original author or project, source link
   and how you used each idea. Note any copied material and its license.

## Swap projects

Reproduce the failure using only the setup instructions and the
incident report. Delay a different event. Record what changed.

Explain in two sentences what **Accepted** means and what to do if
the pages never come out. Leave out the tool names. Which promise
makes that answer possible?

**Exit question.** If you prevent every job from starting, which
of your checks still pass? Which check forces the missing behavior
to become visible?

[Previous — retries](08-retries.md) · [Facilitator rubric](../FACILITATOR.md#graduation-review) · [References](../REFERENCES.md)
