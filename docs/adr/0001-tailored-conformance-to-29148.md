# The specs claim tailored conformance to ISO/IEC/IEEE 29148:2018

Reparo's requirements claim tailored conformance to 29148 (4.5.2, Annex C), not full conformance. There are two information items. One is the stakeholder requirements, `docs/strs.sdoc`, holding the stakeholder needs sorted under the 9.4 items they answer. The other is the software requirements specification, `docs/srs.sdoc`. Both sit in one StrictDoc tree, which 29148 allows (4.4 note 2, clause 7 note 4). The business requirements specification, the system requirements specification and the operational concept are left out. So are some 9.4 items, the site adaptation item (9.6.4.8) and the recommended attributes of 5.2.8 other than identification, rationale and type. The SRS's tailoring statement (section "Tailoring statement", under "Supporting information") lists each deletion with its clause and reason. That statement is the record. This ADR records the decision to tailor.

We tailor because Reparo is a software product specified for any organisation that runs Robots, not for the business of one. Full conformance would mean writing the business requirements, a system requirements specification for a system with no non-software element, and an operational concept that would repeat the stakeholder requirements.

## Considered options

- **Needs inside the SRS's Purpose**: the first skeleton did this. 29148 puts stakeholder needs in the StRS (9.4) and gives the SRS no item for them.
- **Full conformance**: five documents, three of them with nothing of their own to say.
- **Stakeholder requirements restated from the needs**: each need would be turned into a well-formed "shall" statement with Reparo as its subject (6.3.3.5). That would add a layer between the needs and the software requirements, a layer that would only repeat the needs. Each software requirement derives from a need directly (`Derives from`).

## Consequences

- Every requirement except a design constraint carries `Derives from` a stakeholder need, which `scripts/check_spec.py` enforces. A design constraint may name an outside source in its `Rationale` instead; only review checks that.
- Every requirement names its verification method (29148 6.5.2). A requirement verified by test needs a test case, and a test case verifies only such a requirement.
- A new deletion is added to the tailoring statement in the same pull request that makes it.
- This partly supersedes home's ADR 0004, which described "one SRS" with "diagrams UML". The architecture views are C4 model kinds, not UML.
