---
name: quality-25010
description: ISO/IEC 25010:2023 product quality model, applied to Reparo's SRS. Use when writing or reviewing a quality requirement (`QR`) or its `Characteristic`, or deciding whether a statement is a quality requirement at all.
---

The product quality model of ISO/IEC 25010:2023, and how Reparo's SRS uses it: a `QR` names one
*Characteristic / Sub-characteristic* pair in its `Characteristic` field. Clause numbers below are
the standard's. The definitions are paraphrases: the standard is licensed, so cite a clause, write
its meaning in your own words, and keep its text out of the repo.

## Is it a quality requirement?

A statement is a `QR` when it passes every test. A statement that fails one goes to the element
named beside the test.

1. **How well, not what.** The standard splits a product's inherent properties in two: functional
   properties say what it can do, quality properties say how well it does it (Annex C.1). A
   statement that adds a behaviour is an `FR`.
2. **Cross-cutting.** It holds across the whole system. A quality of one feature, endpoint or
   message is that feature's `FR` (the house rule in `AGENTS.md`).
3. **A property of the product.** An outcome of use (Users are satisfied, runs are saved, people
   work faster) belongs to the quality-in-use model, outside 25010: see
   [What 25010 leaves out](#what-25010-leaves-out). Rewrite it as the product property that would
   produce the outcome, or keep it as a stakeholder need.
4. **Inherent.** Price, licence, owner and warranty are assigned properties, changeable without
   changing the software, so they are never quality characteristics (Annex C.1).
5. **Not another element's.** A limit on how Reparo is built is a `DC`; a rule on the information
   Reparo keeps is a `DR`; what crosses a boundary to an external system is an `IR`.

A quality is usually **fleshed out** by functions (Annex C.1 says so): one cross-cutting `QR`, and
the `FR`s that make it true in each subsystem. Write both, and keep the mechanism in the `FR`s.

**Functional suitability is a quality, not a home for functions.** It rates how well the set of
functions fits the tasks: whether it covers them (3.1.1), gives accurate results (3.1.2), and is
free of needless steps (3.1.3). "Reparo shall do X" is an `FR` however important X is.

## Pick the characteristic

1. State the quality in one sentence with the mechanism removed: what must stay true, of what,
   under which conditions.
2. Find the characteristic whose question the sentence answers, in
   [the model](#the-model). Done when its definition covers the sentence without stretching.
3. Pick the sub-characteristic by its definition, never by its name: several names mislead (see
   [Pairs that get confused](#pairs-that-get-confused)).
4. One `QR`, one pair. When two pairs fit, the statement holds two qualities: split it. When none
   fits, re-run [Is it a quality requirement?](#is-it-a-quality-requirement): it is usually an
   `FR`, a `DR` or a quality-in-use outcome.
5. Copy the option from `docs/reparo.sgra` exactly; the grammar is the spelling authority
   (`Time behaviour`, `Resource utilization`, `Analysability`, `Co-existence`).

The pair also decides the SRS section: Interaction capability goes under *Usability requirements*
(29148's section name; the characteristic is no longer called usability), Performance efficiency
under *Performance requirements*, every other characteristic under *Software system attributes*.

25010 names the property and stops there: it gives no measure, threshold or wording. The `QR`'s
criterion is yours to state, and nothing in 25010 can be cited for a number.

## The model

Nine characteristics, forty sub-characteristics (clause 4.1, defined in clause 3), in the
standard's order.

**3.1 Functional suitability**: do the functions meet the stated and implied needs?

- 3.1.1 Functional completeness: the functions cover every specified task and user objective.
- 3.1.2 Functional correctness: results are accurate, to the precision needed.
- 3.1.3 Functional appropriateness: the functions help the task along, with no needless steps.

**3.2 Performance efficiency**: does it meet its time and throughput targets on the resources
it has?

- 3.2.1 Time behaviour: response times and throughput rates meet their targets.
- 3.2.2 Resource utilization: it uses no more than a stated amount of CPU, memory, storage,
  network, energy.
- 3.2.3 Capacity: it meets a stated maximum of some parameter (concurrent users, stored items,
  transactions).

**3.3 Compatibility**: does it work with, and beside, other products?

- 3.3.1 Co-existence: it works while sharing an environment and resources, without harming the
  other products there.
- 3.3.2 Interoperability: it exchanges information with other products, and both sides can use it.

**3.4 Interaction capability** (was Usability): can its users operate it through the user
interface to finish their task?

- 3.4.1 Appropriateness recognizability: users can tell whether it suits their needs.
- 3.4.2 Learnability: stated users learn stated functions in a stated time.
- 3.4.3 Operability: it is easy to operate and control.
- 3.4.4 User error protection: it prevents operation errors.
- 3.4.5 User engagement: it presents functions and information invitingly, encouraging continued
  use.
- 3.4.6 Inclusivity: people of varied backgrounds (age, culture, language, education, ability and
  more) can use it.
- 3.4.7 User assistance: it gives each person the help they need to reach their goals,
  whatever their abilities or disabilities.
- 3.4.8 Self-descriptiveness: it shows the information that makes its use obvious, without a trip
  to the documentation or a help desk.

**3.5 Reliability**: does it keep performing, for a stated period, without interruption or
failure?

- 3.5.1 Faultlessness: it performs without fault under normal operation.
- 3.5.2 Availability: it is operational and reachable when needed.
- 3.5.3 Fault tolerance: it operates as intended despite hardware or software faults.
- 3.5.4 Recoverability: after an interruption or failure it recovers the affected data and
  re-establishes the desired state.

**3.6 Security**: does it give each person and product the data access their authorization
allows, and hold against attackers?

- 3.6.1 Confidentiality: data is accessible only to those authorized.
- 3.6.2 Integrity: system state and data are protected from unauthorized change or deletion,
  malicious or accidental.
- 3.6.3 Non-repudiation: it can prove an action or event took place, so nobody can deny it later.
- 3.6.4 Accountability: an entity's actions trace uniquely to that entity.
- 3.6.5 Authenticity: it can prove a subject or resource is who or what it claims to be.
- 3.6.6 Resistance: it keeps operating while under attack.

**3.7 Maintainability**: can its maintainers modify it effectively and efficiently?

- 3.7.1 Modularity: a change to one component leaves the others unaffected.
- 3.7.2 Reusability: its parts serve as assets in other systems.
- 3.7.3 Analysability: maintainers can assess a change's impact, diagnose a deficiency or the
  cause of a failure, and find what to modify.
- 3.7.4 Modifiability: it can be changed without introducing defects or degrading quality.
- 3.7.5 Testability: an objective, feasible test can show whether a requirement is met.

**3.8 Flexibility** (was Portability): can it keep up when what it must do, where it is used or
what it runs on changes?

- 3.8.1 Adaptability: it can be adapted for, or moved to, different hardware, software or usage
  environments.
- 3.8.2 Scalability: it handles growing or shrinking workloads, or adapts its capacity to
  variable load.
- 3.8.3 Installability: it installs and uninstalls successfully in a stated environment.
- 3.8.4 Replaceability: it can stand in for another stated product, doing that product's job where
  it ran.

**3.9 Safety**: does it avoid states that endanger human life, health, property or the
environment?

- 3.9.1 Operational constraint: it confines its operation to safe parameters when it meets an
  operational hazard.
- 3.9.2 Risk identification: it identifies courses of events that expose life, property or the
  environment to unacceptable risk.
- 3.9.3 Fail safe: on a failure it puts itself in a safe operating mode or reverts to a safe
  condition.
- 3.9.4 Hazard warning: it warns of unacceptable risks early enough to react.
- 3.9.5 Safe integration: it stays safe during and after integration with other components.

### Changed from the 2011 edition

Annex A. Write the 2023 name; a 2011 name in a `QR`, a rationale or a review comment is an error.

| 2011 | 2023 |
| --- | --- |
| Usability | Interaction capability (3.4) |
| User interface aesthetics | User engagement (3.4.5) |
| Accessibility | split into Inclusivity (3.4.6) and User assistance (3.4.7) |
| Maturity | Faultlessness (3.5.1) |
| Portability | Flexibility (3.8) |
| (new) | Self-descriptiveness (3.4.8), Resistance (3.6.6), Scalability (3.8.2) |
| (new) | Safety (3.9) and its five sub-characteristics |
| Eight characteristics, with the quality-in-use model in the same document | Nine; quality in use moved to ISO/IEC 25019, the overview of the models to ISO/IEC 25002 |

The 2023 text itself still says "maturity" once, in an Annex D example: a leftover, not a name to
use.

### Pairs that get confused

- **Capacity (3.2.3) or Scalability (3.8.2).** A fixed ceiling the product must reach is Capacity.
  Following a load that grows or shrinks is Scalability. How fast it answers at that load is Time
  behaviour (3.2.1).
- **The four Reliability subs.** Availability (3.5.2) is the result the other three produce
  together, as its own note says: Faultlessness sets how often it fails, Fault tolerance whether a
  fault becomes a failure, Recoverability how long the outage lasts. Use Availability for an
  uptime target, and the specific one when the statement is about the mechanism's effect.
- **Fault tolerance (3.5.3), Resistance (3.6.6) or Fail safe (3.9.3).** A fault with no attacker
  behind it: Fault tolerance. A malicious actor: Resistance. A failure that would endanger life,
  health, property or the environment: Fail safe.
- **Authenticity (3.6.5), Accountability (3.6.4) or Non-repudiation (3.6.3).** Proving who the
  caller is; tying each action to who did it; proving the action happened at all.
- **Confidentiality (3.6.1) or Integrity (3.6.2).** Who may read; who may change or delete. An
  access rule covering both is two `QR`s.
- **User assistance (3.4.7) is accessibility, not help.** Despite the name it is one half of
  2011's Accessibility. In-product hints and help text are Self-descriptiveness (3.4.8); stopping
  a wrong input is User error protection (3.4.4).
- **Interoperability (3.3.2) or Adaptability (3.8.1).** Talking to another product:
  Interoperability. Running in a different environment: Adaptability.
- **Maintainability (3.7) or Flexibility (3.8).** Changing the product itself, by its maintainers:
  Maintainability. Fitting the product to a changed environment or context of use: Flexibility.
- **Safety (3.9) is about harm to life, health, property or the environment.** A wrong result, a
  lost run or a leaked value is Functional correctness, Reliability or Security. Reach for Safety
  only when the statement names such a harm, and say in the `Rationale` which one.

## Reparo examples

Each shows the split between the cross-cutting quality and the functions that flesh it out. The
terms are `GLOSSARY.md`'s. The `QR` shapes are illustrations of the classification, not accepted
requirements.

**Concurrency of Recoveries.** "Reparo carries out at least N Recoveries at the same time" is a
ceiling: `Performance efficiency / Capacity`. "One Recovery's failure leaves the others running"
is a different quality, `Reliability / Fault tolerance`, so a second `QR`. "Reparo keeps up as the
number of Robots grows" is `Flexibility / Scalability`. Accepting a second connection while one is
open is plain behaviour: an `FR`.

**Robot key security.** "Every interface a Robot reaches accepts only a caller that proves it
holds an enabled Robot key" holds across the system: `Security / Authenticity`. "A Robot key's
value is readable by nobody after it is issued" is `Security / Confidentiality`. Issuing,
disabling and deleting a key are functions of the Robot keys subsystem: `FR`s.

**Secrets masking.** "No part of Reparo stores, logs, exports or sends to a Model provider the
value of a Secret Event" is `Security / Confidentiality`. The Bridge writing `***` in the UI log
and the Errored activity is the mechanism: an `FR` of the Recovery subsystem. Check the glossary's
Secret Event before wording the `QR`: it says what is masked and what isn't.

**Trace retention.** "Reparo keeps a trace for N days" names no characteristic: retention is a
rule on kept information, so a `DR` (or an `FR`, if it means a deletion job). Ask which quality
the retention serves, and write that as the `QR`, if it is cross-cutting:

- a recorded trace survives a Backend failure: `Reliability / Recoverability`;
- nobody can alter or delete a recorded trace: `Security / Integrity`;
- every change a person makes is tied to that person: `Security / Accountability`;
- Reparo holds the traces of N Recoveries: `Performance efficiency / Capacity`;
- whoever maintains Reparo can diagnose a failed Recovery from what was recorded:
  `Maintainability / Analysability`.

A User reviewing and exporting a Recovery's trace is the Traces subsystem's function: `FR`s.

## What 25010 leaves out

Point at these; their texts aren't in reach, so claim nothing about their contents beyond what
25010 says of them.

- **Quality in use** (effectiveness, efficiency, satisfaction and the rest, as outcomes for people
  in a context of use): ISO/IEC 25019. The 2011 edition held this model; the 2023 edition doesn't.
  25010 keeps only the link: product quality influences quality in use (clause 5, Table 1), and
  Interaction capability is the product-side prerequisite of usability, which is now a
  quality-in-use term (3.4, notes 1 and 2). Reparo's `Characteristic` field takes product
  characteristics only.
- **How to specify a quality requirement**: ISO/IEC 25030, the quality requirements framework
  (Introduction). Annex D adds only that quality requirements start from stakeholders, and that
  quality-in-use needs are analysed into the functional and quality requirements of the product.
- **Measures**: the 2502n division. ISO/IEC 25023 gives example measures of product quality, and
  ISO/IEC 5055 automated source-code measures (Annex C.2). Annex C.2 itself only separates
  internal measures (static, from inspecting the product) from external ones (dynamic, from
  running it) and from quality-in-use measures.
- **Data quality**: ISO/IEC 25012. Accuracy, completeness or currency of the *data* Reparo keeps
  is that model's subject; in Reparo's SRS it is a `DR`.
- **How the models fit together and how to use them**: ISO/IEC 25002. **Evaluation**: ISO/IEC
  25040. **IT service quality**: ISO/IEC TS 25011.
