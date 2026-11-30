# agentic-workflow-case-studies

Short case studies showing how AI agents fit into business workflows, with diagrams and plain-English outcomes.

**Who this is for:** project managers, sponsors, recruiters and team leads who want to see how AI work is planned, controlled and checked. No coding is needed. Each study takes about five minutes to read.

## The studies

| Study | In one line |
|---|---|
| [<img src="diagrams/client-portal.png" width="240" alt="Client portal diagram">](studies/01-client-owned-platform.md) | **[1. Moving from a rented platform to one the client owns](studies/01-client-owned-platform.md)**: a portal, records and email under the client's own control, with AI help inside the same rules as people |
| [<img src="diagrams/pipeline-flow.png" width="240" alt="Job pipeline flow diagram">](studies/02-ai-pipeline-with-human-signoff.md) | **[2. An AI-assisted pipeline with human sign-off](studies/02-ai-pipeline-with-human-signoff.md)**: automation sorts and drafts, a named person approves, every step is logged |
| [<img src="diagrams/evidence-gate.png" width="240" alt="Evidence before done diagram">](studies/03-guardrails-against-done-without-evidence.md) | **[3. Guardrails that stop "done" without evidence](studies/03-guardrails-against-done-without-evidence.md)**: how to make a claim of done earn its place |

## How each study is laid out

Every study has the same five parts: **Problem**, **Approach**, **Safeguards**, **Result** and **Lessons**. Each one opens with a line saying whether it is a generic pattern or a demo, so you always know what you are reading.

**About the results.** These studies state no real metrics, no uptime figures and no client quotes. A result is either marked **design intent** (what the approach is built to deliver) or **illustrative** (a figure from a demo with made-up data). Neither is a measured outcome.

## Matching case pages

Each study matches a case page on shohntpm.com, a shorter version written for a general reader. The links go live when the case pages are published:

| Study | Case page |
|---|---|
| 1. Client-owned platform | [Read the case page](https://shohntpm.com/work/client-owned-platform/) |
| 2. AI-assisted pipeline | [Read the case page](https://shohntpm.com/work/ai-pipeline/) |
| 3. Agent guardrails | [Read the case page](https://shohntpm.com/work/agent-guardrails/) |

## Reading aids

- [Glossary](docs/glossary.md): agent, guardrail, audit log, handoff and other terms in plain English.
- [How to read the diagrams](docs/how-to-read-the-diagrams.md): what the boxes, arrows and colours mean, and how to edit a diagram.

## Diagrams

The diagrams are in [diagrams](diagrams), each with its source file in `diagrams/src`. They were drawn for companion repositories in this series and copied here so this repo stands on its own. If a diagram changes, change its source file and rebuild it, rather than editing the picture.

## Check the repo

```
python3 tools/check_repo.py
```

This confirms every study has its five parts and a case-page line (a placeholder or a link), each Result is labelled as design intent or illustrative, the studies contain no percentage signs, currency signs or uptime claims, no document contains a long dash, every diagram is used, and every link and image resolves. It checks the studies for figures, not the other documents.

## About the data

All example content in this repo is made up or generic. Nothing here comes from a real client, employer or person.

## Contact

Shohn Page, shohn.projectmanager@gmail.com

## License

MIT. See [LICENSE](LICENSE).
