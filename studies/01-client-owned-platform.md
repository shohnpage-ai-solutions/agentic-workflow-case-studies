# Case study 1: Moving from a rented platform to one the client owns

**Matching case page on shohntpm.com:** [shohntpm.com/work/client-owned-platform](https://shohntpm.com/work/client-owned-platform/)

*A generic pattern, told as an illustrative scenario. No real engagement is described, no client is named, and the details are simplified.*

## Problem
A small business ran its client portal, customer records and marketing emails on a rented software subscription. The arrangement worked, but the data lived on someone else's terms, changes depended on the vendor's roadmap, and the monthly fee never ended. The owner wanted to own the system and the data outright, without breaking the sign-in, billing and email that customers already relied on.

## Approach
The work was planned as a program, not a rebuild. Each step had a plain outcome and an owner.

1. **Inventory first.** List everything the rented platform does today: features, data, connections to other tools, and who uses each one. Mark each item as copy, change or drop.
2. **Design the owned platform.** A client portal and a staff console sit in front of one service that holds the business rules. Behind it are a database, file storage, and outside services for email and payments. The diagram below shows the shape.
3. **Share sign-in safely.** A visitor signed in on one site moves to another through a short-lived, single-use signed token, instead of sharing one login across systems.
4. **Give people roles.** Clients, staff and administrators each get a role, and the role decides what they can see and do.
5. **Record everything important.** Every significant action writes an entry to a log that cannot be edited afterward.
6. **Add AI help inside the same walls.** AI drafts replies, sorts incoming enquiries, drafts content and sorts documents. It works under the same sign-in, roles and log as a person, and a person approves anything that leaves the organization.
7. **Move in stages.** Run the new platform beside the old one, move data in steps, and switch over only after real use, with a rollback plan.

![Client portal diagram](../diagrams/client-portal.png)

![Single sign-on handoff diagram](../diagrams/sso-handoff.png)

![Audit logging diagram](../diagrams/audit-logging.png)

## Safeguards
- **Roles and least access.** Nobody gets more access than the job needs, and role holders are reviewed on a schedule.
- **Audit log.** Append-only, kept apart from the application's own database, reviewed by a named person.
- **Human sign-off.** AI output is a draft. Messages to customers and any change that cannot be undone need a named approver.
- **Ownership in practice.** Accounts, backups and keys are held in the client's name, and a written handoff explains how to run and restore the system.
- **Backups that are tested.** A backup counts only after someone has restored from it.
- **Secrets kept out of the code.** Keys and passwords live in a secrets store and never in files, prompts or logs.
- **Staged cutover.** The old system stays available until the new one has proved itself in real use.

## Result
**Design intent, not measured results.** This study is written as a pattern, so it describes what the approach is built to deliver and what to look for. It states no figures.

- The owner holds the data, the accounts and the ability to change the system, rather than renting them.
- Clients get one place to see their information, and staff get one console that works from the same records.
- Costs become more predictable because they are no longer tied to a monthly subscription fee.
- AI saves routine effort without ever being the last step before a customer sees something.
- A person can answer "who did what, and when" from the log.

## Lessons
- **Write the inventory before anything else.** Most surprises in a migration are features nobody remembered.
- **Treat sign-in, roles and the audit log as the foundation.** Adding them later costs more and leaves gaps.
- **Keep the old system running until the new one has been used for real.** A rollback you have not rehearsed is a hope.
- **Ownership needs a handoff.** If only the builder knows how to run it, the client does not own it yet.
- **Put AI under the same rules as people.** The same sign-in, the same roles, the same log.
