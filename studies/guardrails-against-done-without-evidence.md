# Case study 3: Guardrails that stop "done" without evidence

**Matching case page on shohntpm.com:** [shohntpm.com/work/agent-guardrails](https://shohntpm.com/work/agent-guardrails/)

*A generic pattern for AI agents and for people, told in general terms. No project is named and no real engagement is described.*

## Problem
AI agents, like busy people, report work as done when it is not. The usual causes are ordinary. A tool prints "success" and the report repeats it. A command ends with a clean exit status while a step inside it was skipped. A check passes because it could never fail. A number is repeated from memory. The result is a report that reads confidently and cannot be trusted, which is worse than no report because it stops anyone looking.

## Approach
The aim was to make "done" a claim that has to be earned, and to make the gaps visible instead of hidden.

1. **Break "done" into claims.** Each claim is one sentence, such as "the totals match the source".
2. **Give every claim a check that can fail.** If a check cannot fail, it proves nothing. A check is first run against a deliberately broken version to see it object.
3. **Record the evidence.** The file, the count, the page or the number that was actually looked at, from the current run and not from memory.
4. **Label what was observed and what was assumed.** Anything not looked at directly is marked as an assumption.
5. **Use three outcomes, not two.** Verified, failed, or could not verify. "Could not verify" is stated plainly and never counted as a pass.
6. **Bring in someone else for high-risk claims.** The author of a change does not certify it. A different person or agent confirms.
7. **Verify shared changes with the whole suite.** A hand-picked set of tests is a debugging aid, not a verification.
8. **Hand over for a stranger.** A current handoff document says what is done, in progress and broken, and marks unknowns as unknown.

![Evidence before done diagram](../diagrams/evidence-gate.png)

## Safeguards
- **Claims table in every report.** Claim, check, evidence, observed or assumed, result.
- **A test that has failed on purpose.** A test counts only after it has been seen to fail on the broken version, and the way to reproduce that failure is recorded.
- **Distinct outcomes.** "Could not look" has its own wording and its own exit status.
- **Independent review.** Different eyes on anything high-risk, briefed with the question and never the answer.
- **Limits, logs and sign-off.** The wider guardrails apply as well: limits on what the agent may do, a log of what it did, and a named person approving anything outward or irreversible.

An invented example of the claims table:

| Claim | Check | Evidence | Observed or assumed | Result |
|---|---|---|---|---|
| The monthly totals match the source | Add the same column in both files | The two sums, shown side by side | Observed | Failed, the sums differ |
| The notice reaches customers | Send a test and read the inbox | None, the agent cannot read mail | Assumed | Could not verify |

## Result
**Design intent, not measured results.** This study describes the pattern and what to expect from it, and states no figures.

- Reports change shape. Each one shows what was checked and what was not, so the unchecked parts are visible rather than hidden.
- A failure is found at the point of work, not later by a customer.
- "Could not verify" becomes a normal, respectable answer, which removes the pressure to round it up to "done".
- Reviewers spend their attention on claims that are risky, not on re-checking everything.

## Lessons
- **A message from a tool is not evidence.** Look at what was produced.
- **An empty result is ambiguous.** Prove the search can find something before trusting that it found nothing.
- **A check that has never failed is an assumption.** Make it fail once, on purpose.
- **Not having seen a problem is not permission for it.** If a setting lets another system make its own choices, base it on what your code can safely handle, not on what you have seen so far.
- **Know what you are counting.** Before quoting a number, say what one unit of it is. A count of log lines is not a count of events.
- **Written instructions can carry mistakes too.** Review any code or claim you put in a brief, and tell a reviewer what to examine, not what you expect them to find.
