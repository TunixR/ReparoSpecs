# Requirement attributes: 29148 against this SRS

Reference for [`requirements-29148`](SKILL.md). 29148 recommends attributes ("should", 5.2.8),
and a claim of full conformance doesn't name that clause (4.2). So an attribute the SRS drops is a
tailoring choice, never a defect. `AGENTS.md` § Fields and `docs/reparo.sgra` define the fields;
this file only maps the standard onto them.

## The attributes of 5.2.8.2

| 29148 attribute | Here | Note |
| --- | --- | --- |
| Identification | `UID` (`FR-nnn` and the rest) and `TITLE` | Kept as the standard has it: unique, never changed, never reused, retired when the element is removed. |
| Version number | dropped | git history and the PR are the change record. |
| Owner | dropped | git history and the PR record who made and approved each change. |
| Stakeholder priority | dropped | Work is prioritised where it is planned, in the issue tracker. |
| Risk | dropped | Weighed where the work is planned, in the issue tracker. |
| Rationale | `Rationale`, required | Also holds the assumptions (5.2.7), and the source when no relation gives one. |
| Difficulty | dropped | As for priority. |
| Type | the element type, and `Characteristic` on a `QR` | See the next table. |

## The type attribute (5.2.8.3)

| 29148 type | Here |
| --- | --- |
| Functional / performance | `FR`. Performance is an attribute of a function, so the bound on one function is that `FR`'s constraint (5.2.8.3; 9.6.14, note). |
| Interface | `IR`, for external interfaces. |
| Process | none: such requirements belong to contracts and plans, outside the SRS. |
| Quality (non-functional) | `QR`, classified by its `Characteristic`. |
| Usability / quality in use | `QR` with an Interaction capability characteristic. |
| Human factors | `QR`, when one arises. |

`DR` and `DC` come from the SRS's content clauses, not from the type list: logical database
requirements (9.6.15) and design constraints (9.6.16).

## Attributes named elsewhere in the standard

| 29148 | Here |
| --- | --- |
| The source of each requirement (6.3.3.7, 6.4.3.3) | The relations up to `SC` and `SN`; otherwise `Rationale`. Code is evidence that a requirement is met, never why it is needed. |
| Trace to parent requirements or needs (6.4.3.5) | *Derives from* an `SN`, on every requirement; a `DC` with an outside source names it in `Rationale`. *Realises* (`FR`, `IR`) and *Serves* (`SC`) add the scenario between them. |
| Trace to system elements (6.4.3.5, 9.6.9) | `Parts`. |
| Links between requirements of one level: none named (3.1.23 and 6.4.3.5 trace up and down only) | *Relies on*, an addition, from a Frontend `FR` to the Backend requirements it presents. |
| Trace to verification and test entities (6.4.3.5) | *Verified by* a `TC`, and `Evidence`. |
| Verification method: inspection, analysis, demonstration or test (6.5.2.2) | `Verification method`, required. `Test` requires a `TC` that verifies the requirement. |
| Inclusion in an approved baseline; explicit agreement (6.4.3.3, 6.4.3.5) | `Review`: `Accepted` is the human reviewer's agreement. |
| Whether the requirement is fulfilled (6.5.2.3) | `Status`. No attribute of 5.2.8: it separates what Reparo does today from what is still to build. |
| Rationale for each stakeholder need (6.3.3.3) | `Rationale` on an `SN`, required. |
| The stakeholders a need comes from (6.3.2 i) | `Stakeholders` on an `SN`. |
