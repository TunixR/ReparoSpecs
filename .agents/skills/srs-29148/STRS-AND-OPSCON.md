# Stakeholder content: the StRS and the OpsCon

The stakeholder branch of [`srs-29148`](SKILL.md): what ISO/IEC/IEEE 29148:2018 puts in a
stakeholder requirements specification (9.4, outline in 8.3.2) and in a system operational concept
(Annex A). Paraphrased; cite the clause, never paste the standard's text.

## From need to stakeholder requirement

A need as a stakeholder first voices it is raw material: it is refined into a stakeholder
requirement that is well formed, and only that enters the specification (5.2.3, 6.3.3.5). Keep the
need as the requirement's source and rationale. The StRS's content is the stakeholders'
responsibility (8.3.1): in Reparo, the user accepts each need in its PR. Wording: the `requirements-29148`
skill.

Stakeholders are wider than users. The minimum set is users and acquirers, and often the
organisation that develops, maintains or operates the system, and regulators (5.2.2). An external
system is an interface, never a stakeholder.

## StRS content items (9.4)

The order and section structure are the project's choice (9.4.1). Items a project has no content
for are tailored out and recorded, as in the SRS.

| Clause | Item | Holds |
| --- | --- | --- |
| 9.4.2 | Stakeholder purpose | Why the organisation wants the system, and how it serves its objectives |
| 9.4.3 | Stakeholder scope | The domain by name, the activities in it, and which of them the system supports; what lies outside |
| 9.4.4 | Overview | The parties in the domain and how they relate, preferably as a diagram |
| 9.4.5 | Stakeholders | Each stakeholder or class, and its relation to the system's development and operation |
| 9.4.6 | Business environment | Outside and inside factors: market, law, technology base |
| 9.4.7 | Mission, goals and objectives | The results to obtain through the system |
| 9.4.8 | Business model | How the goal is reached with the system's support |
| 9.4.9 | Information environment | Organisation-level decisions shared by several systems: portfolio, long-term plan, shared data |
| 9.4.10 | System processes | How and in what context the system supports the activities; each named, numbered and drawn as a sequence of activities |
| 9.4.11 | System operational policies and rules | The rules the system must honour; each named and numbered |
| 9.4.12 | Operational constraints | Conditions imposed on the system while it supports a process |
| 9.4.13 | System operational modes and states | The modes and states operation needs |
| 9.4.14 | System operational quality | The level of quality operation needs: performance, reliability, security, maintainability (ISO/IEC 25010) |
| 9.4.15 | User requirements | Requirements for use: intended outcomes with their quality criteria, required user-system interaction, constraints on the solution; with the context of use they apply in |
| 9.4.16 | Operational concept | The proposed system at a high level, without design: policies and constraints, description, modes, user classes, support environment (Annex A.2) |
| 9.4.17 | Operational scenarios | Named, numbered examples of the system in use, for each kind of user and each situation that matters |
| 9.4.18 | Other detailed concepts | Acquisition, deployment, support, retirement |
| 9.4.19 | Project constraints | Cost and schedule limits, if any |

Sorting one stakeholder statement:

- An outcome a person wants from using the system: user requirement (9.4.15).
- A rule about who may do what, or what must always or never happen: policy or rule (9.4.11).
- A condition or limit on how the system works: operational constraint (9.4.12).
- A level of quality (how many, how fast, how safe): operational quality (9.4.14).
- A result the organisation wants: mission, goals and objectives (9.4.7).
- A named part of the solution ("through the Frontend"): no need at all. Find the need behind it;
  the solution goes in the SRS.

## OpsCon (Annex A, normative)

A user-oriented description of what the system will do and why, in the users' terms. It may be a
document of its own or combined with a specification (A.1). Its operational scenarios are produced
while writing the StRS (A.1). Outline (A.2):

- Scope: identification, document overview, system overview (A.2.2)
- Referenced documents (A.2.3)
- Current system or situation (A.2.4): for a new system, the situation that motivates it
- Justification for and nature of changes (A.2.5)
- Concepts for the proposed system (A.2.6): objectives and scope, policies and constraints,
  description, modes, user classes, support environment
- Operational scenarios (A.2.7)
- Summary of impacts (A.2.8)
- Analysis of the proposed system (A.2.9): benefits, limitations, alternatives considered
- Appendices and glossary (A.2.10, A.2.11)

An operational scenario (A.2.7) is a step-by-step account of how the system operates and interacts
with its users and external interfaces in given circumstances, written so a reader can walk
through it. Cover every user class and every mode, with variants for normal use, exceptions, load
and degraded operation.

## ConOps (Annex B, informative)

The organisation's own account of how it operates, with systems as black boxes. It is no
requirements specification and 29148 doesn't require it. Reparo has no organisation-level
operation to describe: leave it out without a tailoring record.
