# Case study 2: An AI-assisted pipeline with human sign-off

**Matching case page on shohntpm.com:** PLACEHOLDER (link to be added)

*Built as a runnable demo with made-up data, so every figure below comes from invented listings.*

## Problem
Anyone tracking a long list of opportunities, such as jobs, leads or vendor bids, hits the same three problems. The list is too long to read carefully. Judging each item the same way every time is tiring. And once a message is sent on your behalf, a mistake cannot be recalled. The goal was to let automation sort and draft while a person keeps the decisions.

## Approach
1. **Score with a rubric a person can read.** Five weighted parts (title fit, skills, pay, location, seniority) produce a score and a class of A, B or C. The output shows every part, so a person can see why an item ranked where it did.
2. **Treat unknowns honestly.** A listing that does not state its pay is scored as neutral and flagged for a person to check. It is never silently treated as zero.
3. **Cap risky items.** A listing with a red-flag phrase cannot rank above the lowest class, however well it matches otherwise.
4. **Draft within limits.** Replies are drafted only for the best matches, and no more than a set number per run.
5. **Put a person in the middle.** A draft cannot be sent until an approval is recorded under a name, both in the saved state and in the audit log. A rejected or pending draft is refused, and the refusal is recorded. The demo checks that a name was entered, not who the person is.
6. **Keep a tamper-evident log.** Each log line carries the hash of the line before it, so an edited or deleted line in the middle breaks the chain. A separate small head file records the entry count and the last line's hash, so cutting off the end or editing the last line is caught too.
7. **Leave one slot for AI.** The drafting step is a rule-based stand-in so the demo needs no keys. A real AI model would plug in there, seeing only the listing and the profile, with its output going to the approval queue and never to a recipient.

![Job pipeline flow diagram](../diagrams/pipeline-flow.png)

## Safeguards
- **Approval gate.** No send without an approval recorded under a name, and a decision cannot be changed afterward. This is a workflow guard, not a security boundary: anyone who can write to the output folder can rewrite its files.
- **Limits.** Caps on drafts and sends per run.
- **Red-flag cap.** Risky items cannot rank high.
- **Tamper-evident log.** Every action is recorded and the record can be verified.
- **No network modules.** The demo imports no networking modules, and a test checks that.
- **Guardrails are tested by injecting faults.** The tests try an unapproved send, a blank approver name, an edited log line and a red-flagged best match, and expect each to be stopped.

## Result
**Illustrative: these figures come from the demo's made-up data and are not a real outcome.**

- Twelve invented listings sorted into four in class A, four in class B and four in class C. The sample was tuned so the ranking shows a spread. A first draft of the data put four listings at a perfect score and one flagged listing in class B, which showed the rubric was too generous. Fixing it was a rubric change, not a data change.
- Five drafts were made, which is the limit for a run, even though more listings qualified.
- A simulated reviewer approved four drafts and rejected one. An attempt to send the rejected draft was refused and logged.
- The audit log verified as intact at the end of the run.

## Lessons
- **Make the ranking explainable.** If a person cannot see why something ranked first, they cannot correct the rubric.
- **Check that the rubric spreads results.** If nearly everything lands in the top class, the ranking tells you nothing.
- **A red flag needs a cap, not only a penalty.** A strong match can otherwise outweigh a warning sign.
- **Put the model in one small slot.** The rest of the pipeline stays understandable, testable and safe without it.
- **Test the refusal, not just the success.** A guardrail that has never been seen to stop something is an assumption.
