# Wishlist

The unbuilt wishes of the backend's `REQUIREMENTS.md` (version 2.2), each labelled with its id
there, plus the wishes added since, labelled **New**. Wishes the spec already states are left out,
and a wish it states in part keeps only the rest. A wish enters the spec as a fresh requirement,
with a new id, when it is picked up, and leaves this list then. Delete this file when the specs are done.

## Recovery

- **REQ-F-007**: When the gateway can't route a Failure, Reparo falls back to another path instead
  of ending the Recovery unsuccessful.
- **REQ-F-013**: Agents use the business knowledge base while they solve a Failure.
- **REQ-F-014**: Agents hand a task they can't complete to a person, through the Frontend.
- **REQ-F-020**: Reparo rolls back what a failed Recovery did.

## Repairing Processes

- **REQ-F-021**: Given a Process's code, Reparo analyses its structure and finds where it fails.
- **REQ-F-022**: Reparo tells a one-time Failure from a recurring one, and a recurring Failure with
  a known solution from one without.
- **REQ-F-023**: Reparo writes and applies a fix to a Process it can fix.
- **REQ-F-024**: Reparo backs up a Process's code before changing it.
- **REQ-F-025**: Reparo tests a fix where it can.
- **REQ-F-026**: For a Process it can't fix but whose solution it knows, Reparo writes repair
  recommendations for a person.

## Business knowledge base

- **REQ-F-027**: Reparo keeps one business knowledge base of the information about the
  applications its Processes use.
- **REQ-F-028**: The knowledge base holds business process documentation and workflows.
- **REQ-F-029**: The knowledge base can be updated, and keeps versions.
- **REQ-F-030**: Agents query the knowledge base for context while they solve a Failure.
- **REQ-F-031**: Reparo tracks how the knowledge base is used and how much it helps.
- **REQ-NF-004**: A knowledge base query answers within 2 seconds.
- **REQ-NF-009**: A growing knowledge base doesn't slow Reparo down.

## Learning from Failures

- **REQ-F-032**: Reparo analyses past Failures to improve how it solves the next ones.
- **REQ-F-033**: Reparo keeps the Recoveries that worked, to reuse them.
- **REQ-F-034**: Reparo finds recurring Failures and suggests fixes before they recur.
- **REQ-F-035**: Reparo updates what its agents can do from what it learned.

## Accounts and access

- **REQ-F-036**, **REQ-F-044**, **REQ-F-045**: More Roles than Administrator: an Operator,
  who watches Recoveries, handles escalations, approves fixes and manages tools, and a Viewer, who
  only reads dashboards, logs and reports.
- **REQ-F-037**: Organisation spaces, as tenants of one Reparo. Each organisation owns its Users,
  Robot keys, recovery configuration and Recoveries. Nobody sees or changes another
  organisation's data, and an Administrator manages only their own organisation.
- **REQ-F-039**: Reparo logs each session: when it started and ended, and from which IP address.
- **REQ-F-040**: Reparo locks an account after several failed sign-ins.
- **REQ-F-041**: Passwords expire.
- **REQ-NF-020**: Signing in to the Frontend takes multi-factor authentication.
- **REQ-NF-022**: Users sign in through enterprise identity management (LDAP, SAML, OAuth).
- **New**: Personal access tokens, so that a script can call the Backend as a User. Users reach
  the Backend only through the Frontend.

## Watching Recoveries

- **REQ-F-049**: The Frontend shows each running Recovery as it happens.
- **REQ-F-051**: The Frontend sorts Recoveries into resolved, failed and waiting for a person.
- **REQ-F-052**: The Frontend searches and filters past Recoveries by date range, kind of Failure
  and outcome.
- **REQ-F-053**: The Frontend shows how Reparo performs: response times, success rates and resource
  use.
- **REQ-F-054**: Each role gets a dashboard of its own, its widgets arranged by drag and drop.
- **REQ-F-055**: Reports and analyses export as CSV, PDF or Excel.

## Logs and audit

- **REQ-F-046**: Every User can read and export all audit logs, compliance reports and history.
- **REQ-F-056**: The Frontend shows logs as a tree whose levels expand and collapse.
- **REQ-F-057**: The Frontend filters logs by severity, agent, time range and other criteria.
- **REQ-F-058**: The Frontend streams the log of each running Recovery.
- **REQ-F-059**: The Frontend searches logs by keyword, regular expression and context.
- **REQ-F-060**: Reparo keeps an audit trail of every User action and system event that can't be
  changed.
- **REQ-F-061**: Logs are kept and archived under policies an Administrator sets.
- **REQ-F-062**: Logs are correlated across agents and Recoveries.
- **REQ-NF-028**: Reparo keeps audit logs of every User action and system event.
- **REQ-NF-029**: Reparo protects its logs from tampering, and detects it.
- **REQ-NF-030**: Reparo generates compliance reports and audit trails.

## Handing work to people

- **REQ-F-063**: The Frontend queues the Failures handed to people, by urgency.
- **REQ-F-064**: The Frontend shows recommended fixes apart, for a person to check and carry out.
- **REQ-F-065**: A person approves, changes or rejects a proposed fix, with a comment they must
  write.
- **REQ-F-066**: The Frontend guides a person step by step through a task handed to them.
- **REQ-F-067**: Reparo tracks what people do with the work handed to them, and how it ends, to
  learn and to measure.
- **REQ-F-068**: Work handed to people is assigned by expertise or availability.
- **REQ-F-069**: Several people work together on one handed-over task.
- **REQ-F-070**: Reports on handed-over work, with resolution times and each person's performance.

## Notifications

- **REQ-F-096**: Reparo notifies the people concerned when a task completes or is handed to a
  person.
- **REQ-F-097**: Notification channels are configurable.
- **REQ-F-098**: Reparo alerts when a Failure stays unresolved past its service level.
- **REQ-F-099**: Reparo writes summary reports for management.

## Recovery configuration

- **REQ-F-072**: A change to an agent can be rolled back.
- **REQ-F-073**: The Frontend shows the health, performance and error rate of each graph.
- **REQ-F-080**: Reparo validates a tool before agents use it.
- **REQ-F-081**: Reparo measures how each tool is used and how it performs.
- **REQ-F-083**: A new tool waits for an Administrator to review, test and approve it.

## Administration

- **REQ-F-085**: The Frontend manages Reparo's settings, with settings per environment.
- **REQ-F-086**: A change to the settings waits for approval, with an analysis of its impact.
- **REQ-F-087**: The settings can be backed up and restored.
- **REQ-F-088**: Bulk operations on Users, agents and maintenance.
- **REQ-F-089**: Reparo monitors its own health and alerts past thresholds an Administrator sets.
- **REQ-F-090**: A maintenance mode that notifies Users and degrades gracefully.
- **REQ-NF-040**: A change to the settings applies without a restart where it can.
- **REQ-NF-041**: Reparo validates a change to the settings, and can roll it back.

## Performance

- **REQ-NF-001**: Reparo acknowledges a Failure within 5 seconds.
- **REQ-NF-002**: The gateway routes a Failure within 30 seconds of receiving it.
- **REQ-NF-003**: The Frontend shows the current status within 3 seconds.
- **REQ-NF-006**: Reparo takes at least 100 Failures a second.
- **REQ-NF-007**: At least 50 people use the Frontend at the same time.
- **REQ-NF-008**: Agents scale horizontally.
- **REQ-NF-010**: Reparo scales itself with the workload.

## Reliability

- **REQ-NF-011**: Reparo is available 99.9% of the time.
- **REQ-NF-012**: Its critical components fail over.
- **REQ-NF-013**: Planned maintenance takes at most 4 hours a month.
- **REQ-NF-014**: Reparo keeps working with up to 25% of its agents unavailable.
- **REQ-NF-015**: Circuit breakers guard the calls to external systems.
- **REQ-NF-016**: Reparo handles network interruptions and timeouts gracefully.
- **REQ-NF-017**: Transactions are ACID.
- **REQ-NF-018**: Data stays consistent across distributed components.
- **REQ-NF-019**: Backups are taken, and restored, automatically.

## Data protection

- **REQ-NF-024**: All data at rest is encrypted.
- **REQ-NF-025**: All data in transit is encrypted.
- **REQ-NF-027**: Reparo complies with GDPR, HIPAA and SOX where they apply.

## Compatibility

- **REQ-NF-042**: Reparo keeps working with at least the last 2 major versions of each Platform.
- **REQ-NF-043**: Integrations over SOAP and GraphQL, besides REST.
