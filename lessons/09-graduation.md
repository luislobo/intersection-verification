# 9. Graduation project · A shared printer

“Can I borrow you for five minutes?”

This time you’re the one asking. You’ve drawn a box on a whiteboard
at the library and written **Accepted** inside it. The librarian
points at the box. “Does that mean I can go pick up my pages?”

The library has one printer, two patrons and a small print server.
Patrons can submit, cancel or retry a job. A worker accepts one job
at a time. Completion notices can arrive late or twice. Your team
must replace the worker without losing track of accepted jobs.

The librarian reports, “My job disappeared when the previous job finished
a second time.” A developer responds, “The printer was never running
two jobs at once.” Can both be right?

This is an independent assignment. Choose your own representation
and defend it. The earlier labs supply techniques. There is no reference
implementation to copy and no automatic pass from running the course suite.

## Interview the librarian

Write down what the system promises before drawing a diagram.

- What makes two submissions the same job? What if the pages change?
- What can a patron observe after acceptance, cancellation and completion?
- When can a worker be replaced? Can a completion belong to its predecessor?
- Can a job wait forever? Which assumption would rule out that schedule?
- What can the server know about paper that has already left the printer?

Choose a boundary. For a first model, assume atomic changes to the
server's records. Treat physical output as an external observation.
Explain why the chosen boundary matters.

## Deliver an investigation

1. **State machine.** Draw the normal path and a second path with a late
   notice. Label states, event identities, guards and updates. Show how
   the two patrons see the result.
2. **A counterexample.** Model two job IDs, two worker attempts and at
   most one retained old completion. Give TLC a faulty and a corrected
   configuration. Include a negative safety rule, a positive effect
   and a progress claim. Explain any fairness assumption. Mark the
   earliest wrong transition in the failing trace.
3. **A checked argument.** In Lean, prove one transition preserves a
   named obligation. Explain the hypotheses in everyday language.
   Change one rule, keep the theorem and show why the proof fails.
4. **An implementation boundary.** Implement the smallest executable
   scenario that reproduces the report. Save event IDs, outcomes and
   observed states. Replay a good and a bad trace or explain where
   the implementation and model first disagree using a row-by-row table.
5. **A handoff.** Include commands, versions, evidence and limits. Add a
   references section with the original author or project, source link
   and how you used each idea. Note any copied material and its license.

## Swap projects

Give a peer only your setup instructions and the incident report.
Ask them to reproduce the failure and explain the fix. Then have
them delay a different event. Record what changed in your understanding.

Go back to the librarian. Explain in two sentences what **Accepted**
means and what she should do if the pages never come out. Leave out
the tool names. If you can’t answer yet, which promise is missing?

**Exit question.** If you prevent every job from starting, which
of your checks still pass? Which check forces the missing behavior
to become visible?

[Previous — retries](08-retries.md) · [Facilitator rubric](../FACILITATOR.md#graduation-review) · [References](../REFERENCES.md)
