---
name: requirements-29148
description: Wording and attributes of one SRS item under ISO/IEC/IEEE 29148:2018. Use when writing or reviewing a stakeholder need (SN), a requirement (FR, IR, QR, DR, DC) or an operational scenario (SC).
---

How one item of Reparo's SRS is worded and what it carries, so that it is **well-formed** in
29148's sense. Clause numbers are ISO/IEC/IEEE 29148:2018's. The standard is licensed: cite a
clause and paraphrase it, and keep its text out of the repo.

- Which section an item goes in, and the SRS's outline: the `srs-29148` skill.
- The fields each element type has: `AGENTS.md` § Fields and `docs/reparo.sgra`. This skill says
  how to fill them.
- Every domain word: home's `GLOSSARY.md`. One term, one meaning, across the whole set (5.2.6).

## Steps

1. **Place the item on a level** (§ Three levels). The sentence's subject decides it.
2. **Word it** with that level's section below.
3. **Fill its fields** (§ Fields).
4. **Check it**: answer every line of § Checklist for the item, then § The set for the items it
   sits among. Done when each line is a yes, or a named defect you report. Reviewing follows the
   same steps and reports the defects instead of fixing them.

## Three levels

29148 moves from a stakeholder need, through a stakeholder requirement, to a system or software
requirement (5.2.3, 6.3, 6.4). Each step makes the statement more formal and more technical.

| Level | Whose view | Subject of the sentence | In this SRS |
| --- | --- | --- | --- |
| Stakeholder need | The stakeholder's: a goal or concern in their own work, often loose (5.2.3, 6.3.3.3) | A stakeholder | `SN` |
| Stakeholder requirement | The user's view of the capability wanted from the system as a black box; what validation refers to (6.3.1) | Reparo | no element of its own: an `FR`, `IR` or `QR` whose subject is Reparo |
| Software requirement | The supplier's technical view: measurable, and what verification refers to (6.4.1) | Reparo or one of its Parts | `FR`, `IR`, `QR`, `DR`, `DC` |

An operational scenario is no level: it is the aid that turns needs into requirements (6.3.3.4),
written as an `SC`.

**Telling them apart.** A requirement states a capability of the system, never one of its user
(5.2.4). So:

- The subject is Reparo or a Part, or the sentence fixes a mechanism (a key, a screen, a message):
  it is a requirement, whatever element it sits in. Ask "why?" until the answer is something a
  stakeholder wants in their own work. That answer is the need.
- A quality stated of the system ("many at once", "never reaches", "promptly") is a `QR`, or the
  constraint of an `FR`. Stakeholders often hold qualities as implicit needs (6.3.3.3), so the need
  behind one is the concern, in the stakeholder's words: what they fear losing, or want kept.
- A sentence that names the part that must exist (the Frontend, a Bridge) is a design constraint
  or product-perspective text.

**Transforming a need** (6.3.3.4, 6.3.3.5, 6.4.3.3):

1. Walk the scenarios in which the stakeholder meets the need. Each step where Reparo acts gives
   one or more `FR`s; each thing crossing Reparo's boundary gives an `IR`.
2. Name the constraints on any solution: an interface Reparo can't change, a standard, what a
   Robot or a person can do. Each is a `DC`, or the constraint of one requirement.
3. Name the qualities the need depends on (security, capacity, reliability and the rest), and
   give each a measure. Each is a `QR`.
4. Bound only what the need bounds. A condition narrows the designer's options, so add one only
   when the need demands it (5.2.4).

**Starting from existing code runs the other way.** The code shows a behaviour. Write it as a requirement,
then ask "why?" until an `SN` answers. When none does, either a need is missing (propose it) or
the behaviour is incidental to this implementation, and it stays out: it fails *necessary* (5.2.5).

**Tracing back** (6.4.3.5; the outcomes 6.3.2 i and 6.4.2 f). Every item reaches a stakeholder:

- `SN` → its `Stakeholders`.
- Every requirement *derives from* the `SN` it answers (6.4.2 f). A `DC` that a standard, a
  regulation or a project limit imposes names that source in its `Rationale` instead.
- `SC` *serves* `SN`, and `FR` *realises* `SC`, as an aid. An `IR` may *realise* an `SC` too.
- Downward: `Parts` (the elements that carry it), `Verification method`, `TC` *verifies* it,
  `Evidence` (the code test).
- Sideways: a Frontend `FR` *relies on* each Backend requirement it presents. 29148 names no such
  link and forbids none.

## Wording a need

29148 gives a need no syntax. It asks that needs be identified, and defined with their rationale
(6.3.3.3). An `SN` reads as a need when:

- **Its subject is a stakeholder**, one of its `Stakeholders`. A Robot is an actor, not a
  stakeholder: a need the Robot seems to have belongs to its Process author.
- **It states an outcome in the stakeholder's work**, in the present tense, without "shall". A
  quite different Reparo could still meet it: it names Reparo as a whole at most, never a Part or
  a mechanism.
- **It holds one need.** "And" joining two outcomes is two `SN`s.
- **Its `Rationale` says why** the stakeholder needs it, and what it costs them to go without.
  A "so that …" clause is rationale: move it there.
- **It carries the stakeholder's own measure** of success when they have one (6.3.3.3 calls these
  measures of effectiveness).

A need may be loose where a requirement may not: "any Platform" is fine in an `SN`. The
requirements under it supply the bounds.

Example: *A Process author needs a run that stops on a UI failure to reach the end of its Process
without anyone rerunning it or finishing it by hand.*

## Wording a requirement

**Construct** (5.2.4, Figure 1). One sentence, with these slots in this order:

`[Condition] Subject shall Action [Object] [Constraint of action]`

- **Condition**: the event or state under which it applies, one that can be measured or observed
  (3.1.6). "When …" for an event, "While …" or "With …" for a state. One requirement may carry
  several conditions and stay singular (5.2.5).
- **Subject**: Reparo, or the Part that acts: the Backend, the Frontend, a Bridge. `Parts` agrees
  with it. An actor (a User, a Robot) is never the subject: turn "a User can export a Recovery"
  into what the Frontend does.
- **Action** and **Object**: one active verb and the thing it acts on, in glossary terms.
- **Constraint**: the bound on the action: a time, a quantity, an order, a format, a limit.

Figure 1 shows three examples of it. Their Reparo counterparts (illustrative only: the numbers
are invented, and none is in the SRS):

| Shape | Example |
| --- | --- |
| An event as condition, a time as constraint | When a Robot aborts a Recovery, the Backend shall stop the Recovery's agents within 5 seconds. |
| A state as condition, a value as constraint | With 50 Recoveries running, the Backend shall start a further Recovery within 2 seconds of its hand-over. |
| No condition | The Frontend shall list a Recovery's Recovery actions in the order the Robot performed them. |

A constraint may also stand alone as a requirement that bounds no single action (5.2.4): that is
a `DC`.

**Keywords** (5.2.4):

- "shall" marks a requirement, and appears only in a requirement's `Statement`.
- Everything else (an `SN`, a scenario step, a `Rationale`, section text) is descriptive: present
  tense, with "is" and "are". Write "does" or "needs" where "must" comes to mind, since a reader
  takes "must" for a requirement.
- "will" states a fact or context, "should" a goal, "may" an allowance. None of them binds, so
  none belongs in a `Statement`.
- State what the system does: "shall mask", in place of "shall not send". Keep a "shall not"
  only where no positive form says the same thing.
- Active voice, with the acting Part as subject.
- "shall export", in place of "shall be able to export".

**What, not how** (5.2.7, and *appropriate* in 5.2.5). State the behaviour seen at the boundary of
Reparo or of the Part. Python, a library, a table or a class name is design: it stays out, or is
a `DC` when something outside really imposes it. A requirement on the wire points to the robot
contract and restates no message or field.

**Bounded language** (5.2.7). Each class below is vague or unbounded. Write the fix instead.

| Class | Tells | Write instead |
| --- | --- | --- |
| Superlatives | best, most, fastest | the value to reach |
| Subjective words | user-friendly, easy, simple, cost-effective | the observable behaviour, or a measure |
| Vague pronouns | it, this, that, "the above" | the noun again |
| Ambiguous adverbs and adjectives | promptly, quickly, many, significant, minimal, as soon as | a number with its unit |
| Ambiguous logic | or, and/or, and | one requirement per branch |
| Open-ended terms | provide support for, including but not limited to, at least | the closed list |
| Comparatives | better than, faster, higher quality | the baseline and the margin |
| Loopholes | if possible, as appropriate, where applicable | the condition, stated |
| Totality | all, always, never, every | the set a test can enumerate ("each Recovery action of a Recovery"), or the condition |
| Incomplete references | "per the standard", "see the contract" | the document, its edition or version, and the part that applies |

An assumption a requirement rests on goes in its `Rationale`, or in the SRS's Assumptions and
dependencies. A definition is a glossary entry, never a requirement (5.2.7).

## Wording a scenario

A scenario is an imagined sequence of events in which Reparo meets its users and surroundings
(3.1.17). 29148 asks for the following (9.4.17, A.2.7; 5.2.4 for the viewpoint):

- **A unique name and number**: the `SC` id and a `TITLE` that names the activity.
- **A walk-through, step by step.** One step is one actor or Part doing one thing: an event, an
  action, a stimulus, or information passing between two of them. A reader who follows the steps
  sees how the parts work together.
- **The actor's viewpoint.** Steps say what the actor does and what Reparo answers, at the level
  of its Parts, never inside one.
- **Descriptive wording**: present tense, no "shall". A scenario finds requirements. It is not
  one.
- **Variations**: normal operation is the Main flow. Exceptions, load and degraded operation are
  Alternative flows, when they happen for this scenario. A flow may show what Reparo refuses to
  do.
- **As many scenarios, in as much detail, as the risk calls for.** Recovery earns more than
  signing out.

Each step where Reparo acts is covered by at least one requirement that *realises* the scenario.
A step with none is a missing requirement, or a step to cut.

## Fields

- **`Statement`**: the one sentence above.
- **`Rationale`**: why the requirement is needed (5.2.8.2), the assumptions it rests on (5.2.7),
  and its source when no relation gives one (§ Three levels, tracing back). "The Backend does
  this" is `Evidence`, never a reason. Name what goes wrong for someone without this requirement: a
  sentence that would fit the next requirement as well explains neither. The detail that would
  over-constrain the `Statement` also goes here (5.2.5, note on *appropriate*).
- **`Parts`**: the allocation to system elements (6.4.3.5, 9.6.9). It agrees with the subject.
- **`Status`** and **`Evidence`**: the trace forward to the code that fulfils the requirement
  (6.5.2.3). `Evidence` proves that the code does it. It proves neither *necessary* nor
  *correct*.
- **`Verification method`**: how it will be shown met: inspection, analysis, demonstration or
  test (6.5.2.2). Pick the method or methods the Verifiable check below describes. `Test` needs a `TC`.
- **`Review`**: the human reviewer's agreement (6.4.3.5). Write `Proposed`.
- **`Characteristic`** (`QR`): the refinement of the type attribute (5.2.8.3 points to ISO/IEC
  25010).

Which attributes of 5.2.8 the SRS keeps as these fields, and which it drops on purpose:
[`ATTRIBUTES.md`](ATTRIBUTES.md). Read it before proposing a new field, or when asked why one is
missing.

## Checklist

The nine characteristics every requirement has (5.2.5). They bind `FR`, `IR`, `QR`, `DR` and
`DC`; § Wording a need and § Wording a scenario are the checks for `SN` and `SC`.

- [ ] **Necessary**: a Reparo without it would fail some need, and no other requirement already
  covers that. For behaviour already built: an implementation that left it out would be
  deficient to a stakeholder, not merely different.
- [ ] **Appropriate**: it sits at the boundary of Reparo or of a Part, and leaves the design
  open.
- [ ] **Unambiguous**: one reading only. Every domain word is a glossary term, and § Bounded
  language finds nothing.
- [ ] **Complete**: it is understood alone, without its neighbours, its title or its scenario.
  Every slot it needs is filled: under what condition, to what bound.
- [ ] **Singular**: one capability, characteristic or constraint. An "and" or "or" joining two
  actions or two objects is two requirements.
- [ ] **Feasible**: `Implemented` shows it. For `Not implemented`, nothing known stands in the way.
- [ ] **Verifiable**: you can describe the test, demonstration, inspection or analysis that
  proves it (6.5.2.2), with a pass criterion. A measure makes this easy (5.2.5).
- [ ] **Correct**: it says what the need behind it wants, and, when `Implemented`, exactly what
  the code under `Evidence` does. Where the two differ, report it.
- [ ] **Conforming**: the construct above, the grammar's fields, and `scripts/render.sh` passes.

## The set

Checked across the requirements an item sits among: its subsystem, then the SRS (5.2.6).

- [ ] **Complete**: every `SN` and every scenario step where Reparo acts is covered, and nothing
  is left TBD, TBS or TBR. An undecided point is an open question for the user, kept out of
  the SRS.
- [ ] **Consistent**: no two requirements say the same thing, overlap or conflict. One glossary
  term per concept, and one unit per quantity.
- [ ] **Feasible**: the requirements can all hold together.
- [ ] **Comprehensible**: a reader sees what Reparo is expected to do and where it sits among its
  actors.
- [ ] **Able to be validated**: meeting the whole set would meet the needs. Each `SN` is reached
  by requirements that are enough for it.
