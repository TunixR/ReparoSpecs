---
name: test-cases-29119
description: Test cases (`TC`) in the SRS's Verification chapter, shaped by ISO/IEC/IEEE 29119-3:2021. Use when writing or reviewing a `TC`, or when changing the `TC` fields or what the SRS claims about 29119-3.
---

A `TC` is one test case of a 29119-3:2021 **test case specification** (clause 8.3.3): what state the system starts in, what is done to it, and what must be observed. The Verification chapter is that specification, tailored. `AGENTS.md` and `docs/reparo.sgra` own the fields and file layout; this skill says what goes in each field.

Changing the `TC` fields, adding a test artefact (coverage items, procedures, results), or wording a conformance claim? Read [`TAILORING.md`](TAILORING.md) first: it holds the standard's full document chain, what the SRS drops, and what a tailored claim must record.

## Fields

| 29119-3 item | Clause | `TC` field | What it holds |
| --- | --- | --- | --- |
| Unique identifier | 8.3.3.2 | `UID` | `TC-nnn`; it never changes, because traces hang on it. |
| Objective | 8.3.3.3 | `TITLE` and `OBJECTIVE` | The case's focus. The standard lets this be a title; here `TITLE` names the case in a few words and `OBJECTIVE` is one sentence saying what the case shows. |
| Priority | 8.3.3.4 | none | Dropped: the item is "if needed", and the SRS orders no test execution. |
| Traceability | 8.3.3.5 | *Verifies* | The standard traces a case to its test coverage items; here it goes straight to the requirements (see Coverage). |
| Preconditions | 8.3.3.6 | `PRECONDITIONS` | The state the system and its data must be in before the inputs. It may name another `TC` whose execution leaves that state. |
| Inputs | 8.3.3.7 | `INPUTS` | Each action an actor performs on the system to reach the point where the result can be judged. Number them when order matters, and state any timing between them. Give a value when the value decides the outcome (a boundary, a limit); otherwise name the data. |
| Expected results | 8.3.3.8 | `EXPECTED_RESULTS` | Every output and behaviour the system must show in response, with values and tolerances where the requirement has them. |

An expected result is **observable**: 29119-3 defines it as behaviour predicted beforehand that can be observed (3.2), and a test result is pass or fail by comparing it with what happened (3.22). Write each one so that an actor outside the system could see it and two readers would agree on pass or fail.

## Coverage

29119-3 derives cases in three steps: a **test model** of the behaviour (8.2), the **test coverage items** a technique finds in that model (8.3.2), then cases that exercise those items (8.3.3). The standard's own examples of a test model include requirements statements (3.16), and a model that already exists needs no specification of its own (8.2.1). So here:

- The test model of a `TC` is the requirement it *verifies*.
- Its coverage items are the cases that requirement's `Statement` tells apart: the stated behaviour under its condition, and each alternative the statement or its scenario's alternative flows name (a valid and an invalid partition, each side of a limit). They stay unwritten, which 8.3.2.1 allows.
- Write one `TC` per coverage item. A `TC` *verifies* every requirement its expected results prove, and no others.

Done when every coverage item of the requirements in hand has a `TC`, or you have told the owner which ones have none.

## Implementation-neutral

The SRS defines Reparo whatever it is written in, and a Bridge on any Platform. A `TC` is **neutral** when it would stay true, word for word, for another implementation and for a Bridge not yet written.

- Speak in actors and `GLOSSARY.md` terms: a Robot, a User, the Backend, a Robot key, a Recovery.
- Describe state, actions and results as an actor meets them at the system's edge. For the wire, point to the robot contract as requirements do.
- Leave to the code tests: endpoint paths, header and field names, status and close codes, table and column names, fixtures, mocks, test names and the tool that runs them.

```
[TC]
UID: TC-001
TITLE: A disabled Robot key is refused
OBJECTIVE: Show that a Robot cannot start a Recovery with a disabled Robot key.
PRECONDITIONS: >>>
A Robot key exists and is disabled.
<<<
INPUTS: >>>
A Robot opens a recovery connection, presenting that Robot key.
<<<
EXPECTED_RESULTS: >>>
- The Backend refuses the connection before it accepts a recovery payload.
- No Recovery is recorded.
<<<
RELATIONS:
- TYPE: Parent
  VALUE: FR-nnn
  ROLE: Verifies
```

(`TC-001` and `FR-nnn` are placeholders: take the next free `TC` id and the real requirement.) The same case written against the code would name the header, the socket's close code and the key's row; those belong to the test that `Evidence` names.

## Procedures and code tests

A **test procedure** (8.4) is the layer below a test case: cases put in execution order, with the start-up actions before them and the wrap-up after. 29119-3 gives "test script" as another name for its specification (3.21). The SRS has none. The automated tests named in a requirement's `Evidence` are the procedures: each one sets up the preconditions, performs the inputs and asserts the expected results, and its CI run is the actual result and test result (8.9).

**Capacity is the exception.** A load test runs on a developer's machine, never in CI, so a requirement whose `Characteristic` is Performance efficiency / Capacity takes its actual result from a **recorded run** instead: the date, the commit, the machine and the figures, kept in its `Evidence` next to the load test. A run counts only if its figures meet the `TC`'s expected results; until one does, the requirement stays `Not implemented`. Every other requirement verified by Test keeps its CI run.

The trace runs `TC` → *Verifies* → requirement → `Evidence` → code test. A `TC` never names a test.

- **Requirement `Implemented`**: read the tests in its `Evidence` and check that at least one performs the `TC`: same starting state, same action, every expected result asserted. Several tests may perform one `TC` (one per Part), and one test may perform several.
- **No test performs it**: keep the `TC` as the requirement demands it, and report the gap to the owner. Never weaken a `TC` to match a test, and never write one for behaviour a test has but no requirement states: that is a missing requirement.
- **Requirement `Not implemented`**: write the `TC` from the statement alone; it is the acceptance test for whoever builds it.

## Review

A `TC` passes review when all of these hold:

- Every field is filled, and it *verifies* at least one requirement.
- Each expected result follows from a verified requirement's `Statement`, and is observable.
- The inputs and preconditions are enough to reproduce the case without reading code.
- It is neutral.
- It has no priority, steps for a tool, diagram, actual result or pass/fail status.
- The requirements × `TC` matrix is left to StrictDoc: no hand-written table.
