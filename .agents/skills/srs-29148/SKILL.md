---
name: srs-29148
description: ISO/IEC/IEEE 29148:2018 structure for Reparo's requirements specification, saying which information item and which SRS section holds what. Use when writing or reviewing a section of the SRS (`docs/*.sdoc`), when deciding where a stakeholder need, scenario, actor or requirement belongs, or when omitting, merging or adding a section.
---

Reference for the structure of Reparo's SRS under ISO/IEC/IEEE 29148:2018: the information items,
what each SRS content item holds, how the SRS traces to stakeholder needs, and how to tailor.
Wording one need or requirement (syntax, characteristics, attributes: 5.2.4 to 5.2.8) is the
`requirements-29148` skill's ground.

The standard is licensed. The owner keeps the PDF outside the repo
(`~/Documents/ISO/29148-2018.pdf`); read a clause with `pdftotext -f <first> -l <last> <pdf> -`
(PDF page = printed page + 8). Paraphrase it and cite the clause number. Its text never enters a
repo file.

## Content is normative, the outline is an example

- Clause 9.6 lists the SRS's **content items** and is normative (9.6.1). Clause 8.5.2's Figure 8 is
  an example outline, a guideline.
- The order and the section structure are the project's choice (9.6.1). Renaming, reordering,
  nesting or merging sections is free while every content item stays findable under a heading
  that names it.
- Leaving a content item out is **tailoring**: see § Tailoring.
- Adding content beyond 9.6 is always allowed (Annex C.2.3, NOTE 1). An addition goes beside the
  content items, in a section of its own; it never fills one of them.

## Which information item holds what

29148 names four specifications (clause 7) and two concept documents. Each answers a different
question, and a statement belongs to the item whose question it answers.

| Item | Clause | Whose view, what it answers | Holds |
| --- | --- | --- | --- |
| BRS, business requirements specification | 9.3 | The organisation: why the system is wanted | Business purpose, goals, business processes |
| StRS, stakeholder requirements specification | 9.4 | The stakeholders: what they need the system to do for them | Stakeholders, **stakeholder needs turned into stakeholder requirements**, user requirements, the operational concept, **operational scenarios** |
| SyRS, system requirements specification | 9.5 | The technical view of a system with non-software elements | System requirements |
| SRS, software requirements specification | 9.6 | The technical view of a software product | Software requirements, their context and their verification |
| OpsCon, system operational concept | Annex A (normative) | The users: how this system will be operated | Current situation, proposed system, user classes, operational scenarios (A.2.7) |
| ConOps, concept of operations | Annex B (informative) | The organisation's leadership: how it runs its operations, systems as black boxes | Strategy, governance |

- **A stakeholder need is StRS content, never an SRS content item.** No item of 9.6 holds needs.
  Needs are elicited (6.3.3.3), then transformed into well-formed stakeholder requirements
  (5.2.3, 6.3.3.5), and those go in the StRS. In Reparo: every `SN`.
- **Operational scenarios** in 29148's sense (3.1.17, 9.4.17, A.2.7) describe use from the user's
  viewpoint and are StRS or OpsCon content. The SRS's Product functions (9.6.5) may be described
  with use cases, user stories and scenarios: those summarise what the software does. In Reparo an
  `SC` is the second kind; a scenario written to show a stakeholder's need in use is the first.
- **Use cases** serve both levels: to draw out stakeholder requirements from actors' goals
  (6.3.3.4), and to describe product functions (9.6.5) or capture requirements (5.2.4).
- **Reparo is all software**, so its technical specification is an SRS, with no SyRS above it
  (clause 7 NOTE 1; 9.6.3 a allows several products in one SRS). A Reparo without a BRS, StRS, SyRS
  or OpsCon is tailored conformance (§ Tailoring).

### One document may carry several items

29148 describes each item as a separate document only for ease of reference. Items conform when
split, held in a repository or **combined into one document** (4.4 NOTE 2); the StRS may sit inside
another item while it can still be clearly referenced as the StRS (clause 7 NOTE 4); no physical
document is required while the content is easy to reach and logically organised (clause 7).

So Reparo's stakeholder content may live in one StrictDoc tree with the SRS. The condition is
separation: a part of its own (a top-level part of `srs.sdoc`, or an `.sdoc` of its own), titled so
that it reads as the stakeholder requirements, holding the 9.4 items it uses, while every 9.6 item
keeps exactly its own content. Putting needs inside Purpose, Scope or any other 9.6 item is
misplacement, whatever the file. For the 9.4 items and the OpsCon outline, read
[`STRS-AND-OPSCON.md`](STRS-AND-OPSCON.md) before writing or reviewing stakeholder content.

## The SRS content items, in the standard's order

General content of any specification (9.2): a title and a **revision notice** (9.2.1); a table of
contents, a list of figures and a list of tables (9.2.2); definitions (9.2.3); references (9.2.4);
acronyms and abbreviations (9.2.5).

For each item: what it holds, then what to keep out of it and where that goes.

**9.6.2 Purpose.** The purpose of the software: why Reparo exists, in a few sentences.
Out: stakeholder needs and requirements (StRS, 9.4); what the software does and its benefits
(Scope); the problem's background (Supporting information, 9.6.20 c); what the document is for.

**9.6.3 Scope.** Four things: (a) the product or products by name; (b) what they will do; (c) the
application of the software, with its benefits, objectives and goals; (d) agreement with any
higher-level specification. What the product leaves out belongs here too (9.5.3 b asks it of a
system's scope).
Out: how the spec was produced or is maintained (Supporting information); where its sources are
(References); individual needs (StRS).

**9.6.4 Product perspective.** The product's relation to other products and to any larger system
it is part of, with a block diagram of that larger system, its interconnections and external
interfaces. Then how the software operates within nine constraints, each one a sub-item:

- **9.6.4.1 System interfaces**: each interface to the larger system, and the software function
  that serves it.
- **9.6.4.2 User interfaces**: the logical characteristics of each interface with its users.
- **9.6.4.3 Hardware interfaces**: logical characteristics, devices supported, protocols.
- **9.6.4.4 Software interfaces**: each *required software product* (name, version, source) and
  each interface to another application: its purpose, and its message content and format or a
  reference to the document that defines it. A well-documented interface needs only that
  reference, and the reference is then required.
- **9.6.4.5 Communications interfaces**: network protocols.
- **9.6.4.6 Memory constraints.**
- **9.6.4.7 Operations**: modes of operation, interactive and unattended periods, data-processing
  support, backup and recovery.
- **9.6.4.8 Site adaptation requirements**: data or initialisation specific to a site, and the
  features to change per installation.
- **9.6.4.9 Interfaces with services**: SaaS and cloud services the software talks to.

These sub-items describe; the binding interface requirements (`IR`) go in 9.6.11, which
complements them without repeating them. External systems Reparo deals with (the `ACT`s of kind
System) are described here. Out: the product's internal decomposition (Apportioning, 9.6.9).

**9.6.5 Product functions.** A summary of the major functions, organised so a first-time reader
follows it, with no detail. Use cases, user stories and scenarios may describe them (`SC`).
Out: "shall" statements (9.6.12).

**9.6.6 User characteristics.** The general characteristics of the *groups of people* who use the
product: education, experience, technical expertise, disabilities. It gives the reasons behind
later requirements and states no requirement itself (`ACT`s of kind Person). Out: systems
(9.6.4); the list of stakeholders, who are more than the users (StRS, 9.4.5).

**9.6.7 Limitations.** A general description of whatever else limits the supplier's options:
regulation and policy, hardware limits, interfaces to other applications, parallel operation,
audit and control functions, protocols, quality requirements, criticality, safety and security
considerations, limits coming from other systems. Out: the binding requirement behind a
limitation (its own 9.6.11 to 9.6.18 section); rules about the document.

**9.6.8 Assumptions and dependencies.** Factors outside the software's control that the
requirements rest on: if one changes, the SRS changes. They are not design constraints.

**9.6.9 Apportioning of requirements.** The requirements allotted to software elements (in
Reparo, `Parts`), summarised in a cross-reference table of function against element, and the
requirements that may be delayed to a later version. The view of Reparo's own parts supports this
item.

**9.6.10 Specified requirements.** The frame for 9.6.11 to 9.6.18. Every requirement in it is
uniquely identified, cross-referenced to related documents, and detailed enough to design and
verify against. Together they cover every input, every output and every function. Only this item
holds "shall" statements.

**9.6.11 External interfaces.** Every input into and output from the software (`IR`), each with:
name, purpose, source or destination, valid range and accuracy, units, timing, relationships to
other inputs and outputs, data formats, command formats, data items.

**9.6.12 Functions.** The fundamental actions (`FR`): validity checks on inputs, the sequence of
operations, responses to abnormal situations (error handling and recovery included), the effect
of parameters, how outputs relate to inputs. They may be partitioned into sub-functions (Reparo's
subsystems) without implying a design. A numerical limit on one function stays with that function
(9.6.14 NOTE).

**9.6.13 Usability requirements.** Usability and quality-in-use requirements: measurable
effectiveness, efficiency, satisfaction and avoidance of harm, in a stated context of use (`QR`).

**9.6.14 Performance requirements.** Numerical requirements on the software as a whole (`QR`):
static ones (simultaneous users, amount of information; sometimes titled Capacity) and dynamic
ones (work done in a period, at normal and peak load). Each in measurable terms.

**9.6.15 Logical database requirements.** For information kept in a database (`DR` and the class
model): types of information, frequency of use, access, entities and relationships, integrity
constraints, security, retention.

**9.6.16 Design constraints.** Constraints on the design (`DC`) imposed by exactly three sources:
external standards, regulation, project limitations. Out: a constraint a stakeholder imposes
(StRS, then the requirement it becomes).

**9.6.17 Standards compliance.** Requirements derived from existing standards or regulations
(report formats, data naming, audit tracing). A standard an interface follows is cited by that
interface's `IR`; this item then says so or is tailored out.

**9.6.18 Software system attributes.** Required attributes of the product (`QR`): reliability,
availability, security (data privacy included), maintainability, portability; the list is open.

**9.6.19 Verification.** The verification *approach and method* planned for the requirements,
arranged in parallel with 9.6.10 to 9.6.18. The methods are inspection, analysis or simulation,
demonstration and test (6.5.2). Test cases (`TC`, ISO/IEC/IEEE 29119-3) are an addition that may
sit with it; they don't supply the method of a requirement that has no test.

**9.6.20 Supporting information.** Background that helps the reader: the problem the software
solves, sample input and output formats, studies, how the spec was produced. The SRS states
whether this information is part of the requirements.

## Tracing to stakeholder needs

The chain is stakeholder → need → stakeholder requirement → software requirement → verification.

- Stakeholder requirements trace to the stakeholders and their needs (6.3.2 i).
- **Every** software requirement traces up to the stakeholder requirement it was derived from
  (6.4.2 f; 6.4.3.5), whatever its type: an `IR`, `QR`, `DR` or `DC` needs a source as much as an
  `FR`. A requirement derived from a study or a decision traces to that, and it to the requirement
  that prompted it.
- A requirement also traces down to the software elements that carry it and to the verification
  that satisfies it (6.4.3.5).
- In the SRS itself the trace shows in three places: Scope agrees with the higher-level
  specification (9.6.3 d), Product perspective relates the larger system's requirements to the
  product's functions (9.6.4), and each requirement is cross-referenced to related documents
  (9.6.10 b).
- A scenario may sit between a need and a requirement, as an aid. The requirement's own link to
  its source is what the standard asks for.

In StrictDoc a trace is a relation with a role, declared in `docs/reparo.sgra`. The roles each
type must carry are in `AGENTS.md` and checked by `scripts/check_spec.py`.

## Tailoring

Full conformance means producing all four specifications and the OpsCon with all their content
(4.2); it permits no tailoring (C.1). Anything less is **tailored conformance** (4.5.2), reached through Annex C:

1. Write down the circumstances that justify it (C.2.3 a): size, novelty, the other standards in
   use, the resources available.
2. Get the affected parties' input (C.2.3 b). In Reparo, the user decides it in the PR.
3. Delete the content items selected (C.2.3 c), and declare what was tailored (4.5.2).

- **Omitting** an information item (BRS, SyRS, OpsCon) or a content item (a 9.6.x) is a deletion:
  record it.
- **Changing** what an item holds is a deletion plus an addition (C.2.3, NOTE 2): record the
  deletion.
- **Merging or moving** sections deletes nothing: it needs no record while each item stays
  findable.
- **"None"** is content: the item is addressed and empty, with the reason (no hardware interface).
  An item left out because the spec's scope excludes its subject (site adaptation, when
  configuration is out of scope) is a deletion; write it as one.

Record each deletion once: the clause, what it asked for, and why Reparo leaves it out, in a
tailoring statement inside the specification (with Supporting information), and the decision in
an ADR (`docs/adr/` here for this repo's, home's for one that binds other repos).

## Reviewing a section

A section passes when all of these hold:

- Its content answers its item's clause above, and nothing in it is listed as *out*.
- Every element sits under the item its type belongs to. Where `AGENTS.md`'s Elements table or
  the current outline places a type elsewhere, that is a recorded tailoring or a defect: name it
  in the PR with the clause, and leave moving elements to the owner's decision.
- "Shall" appears only under Specified requirements, and in stakeholder requirements.
- Every 9.6 and 9.2 item is present, or says "None" with a reason, or is in the tailoring record.
- Every requirement has a link up to its source and a planned verification method.
