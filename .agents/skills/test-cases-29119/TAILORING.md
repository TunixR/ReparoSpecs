# How the SRS tailors 29119-3:2021

Reference for [`test-cases-29119`](SKILL.md). Clause numbers are ISO/IEC/IEEE 29119-3:2021's. The standard is licensed: paraphrase it and cite the clause; never paste its text into a repo.

## Tailoring is allowed, and has rules

- Names, headings and layout are free: documentation may be re-titled, combined with other documents, or kept as records in a tool, and the standard's nomenclature is not mandatory (4.1.1). A `TC` element inside an SRS is a valid form.
- **Full conformance** means meeting every "shall" of clauses 5 to 8 and Annex A (4.1.2). Annex A marks every item below as "shall", priority included.
- **Tailored conformance** means recording the subset of documentation used and meeting the "shall"s of that subset; each unmet "shall" needs a recorded justification, and the tailoring decisions are recorded with their rationale and agreed by the stakeholders (4.1.3).
- The SRS says its test cases are "written with the fields of" 29119-3. That is not a conformance claim. Before anyone writes "conforms to", the Verification chapter must state the subset and the reasons below.

## The standard's chain, and what the SRS keeps

| 29119-3 document | Clause | Holds | In the SRS |
| --- | --- | --- | --- |
| Test model specification | 8.2 | A representation of the behaviour under test, with its technique and completion criterion, and the trace **to requirements** (8.2.7) | Not written. The requirement is the model: requirements statements are among the standard's examples of one (3.16), and an existing model needs no specification (8.2.1). |
| Test coverage items | 8.3.2 | What a technique finds in the model: id, description, priority, trace to the model (8.3.2.5) | Not written. The standard notes they are not always documented, being a draft of the cases (8.3.2.1). |
| Test cases | 8.3.3 | Id, objective, priority, trace to coverage items, preconditions, inputs, expected results | Kept, as `TC`, without priority. |
| Test procedure specification | 8.4 | Cases in execution order, start-up, wrap-up, links to other procedures | Not written. The code tests in `Evidence` play this part. |
| Test data and environment requirements, readiness reports | 8.5 to 8.8 | What executing the tests needs | Out: they belong to each repo's test setup. |
| Actual results, test result, execution log, incident report | 8.9 to 8.11 | What happened when the tests ran | Out: CI runs and each repo's issue tracker. A capacity requirement's load test never runs in CI: its actual result is a recorded run (date, commit, machine, figures) in the requirement's `Evidence`. |

**Traceability** is three hops in the standard: case → coverage item (8.3.3.5) → model (8.3.2.5) → requirement (8.2.7). With the requirement as the model and the coverage items unwritten, the hops collapse into *Verifies*. The standard allows the trace to live in a test traceability matrix, which it also calls a requirements verification table (3.26): StrictDoc's requirements × `TC` matrix is that.

**Priority** (8.3.3.4) is defined as "if needed" and exists to order execution. The SRS orders none, so the field is dropped; the owner's decision is in home issue #89.

**Common information** (clause 5: identifier, issuing organization, approval authority, change history, status, introduction, scope, references, glossary) is owed once per document, not per test case. The SRS and its git history carry it for the Verification chapter.

## Test conditions

The 2013 edition had a **test design specification** holding feature sets and **test conditions**. The 2021 edition removed both: test models replace test conditions (Foreword, Annex T), the test model specification replaces the test design specification, and coverage items moved into the test case specification. Use the 2021 words. When a source says "test condition", read it as one aspect of the model, here a condition in a requirement's statement.

## When a requirements-level SRS would need more

Write coverage items down only if the owner asks to measure coverage against a stated criterion: the standard ties the number of cases to a coverage criterion from the test plan (8.3.3.1), and the SRS has no test plan. Where they would go is the owner's call. Add a test model specification only if cases start to derive from a model that is not a requirement, such as a state machine drawn for testing alone.

## Examples in the standard

Annex H (test model), Annex I (test cases: I.2 shows the full item set for a state-transition model) and Annex J (procedures) each give a lightweight tailored example and a detailed full-conformance one (Annex B explains the pair). Annex S maps the superseded IEEE 829 documents onto these clauses.
