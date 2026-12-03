---
name: architecture-views-42010
description: ISO/IEC/IEEE 42010:2022 for Reparo's architecture views. Use when writing or reviewing an architecture view, its viewpoint, a model kind or legend, or a correspondence between views or diagrams.
---

Reference for the architecture views in Reparo's specs, grounded in ISO/IEC/IEEE 42010:2022
(second edition). Clause numbers below are that edition's. The standard is licensed: paraphrase it
and cite the clause, in the specs as here.

Reparo applies 42010 **lightly**: every view has a governing viewpoint that states what clause 8.1
asks, views are linked by recorded correspondences, and the specs claim no conformance as an
architecture description. § Applied lightly says what that drops and how to word it.

## Concepts

| Term | Meaning | Clause |
| --- | --- | --- |
| Entity of interest (EoI) | What the description is about. For Reparo's views: Reparo, the Bridge included. | 3.12, 5.2.1 |
| Environment | The things around the EoI that influence it: the Robot, the external systems, the people. | 3.13 |
| Architecture description (AD) | The work product that expresses an architecture. The architecture itself is abstract. | 3.3, 5.2.2 |
| AD element | Any identified or named part of an AD: a stakeholder, concern, aspect, viewpoint, view, view component, model kind, legend, correspondence, decision. Also each thing a model kind introduces, such as one container in a diagram. | 3.4, 5.2.9 |
| Stakeholder | A role, person or organisation with an interest in the EoI. | 3.17, 5.2.3 |
| Concern | A matter that is important to a stakeholder. Best written as a question. | 3.10, 6.4 note 3 |
| Aspect | A part of the EoI's character: structural, behavioural, functional, informational. Aspects refine concerns; expert practice names them, where stakeholders name concerns. | 3.9, 5.2.5 |
| Stakeholder perspective | A way of thinking about the EoI that a group of stakeholders shares (operational, development, deployment). | 3.18, 5.2.4 |
| Architecture viewpoint | The conventions for creating, reading and using a view. It *frames* concerns, and is independent of the EoI, so it can govern views of other entities. | 3.8, 5.2.7 |
| Architecture view | A part of the AD that *addresses* the concerns its viewpoint frames, for this EoI. One viewpoint governs one or more views. | 3.7, 5.2.7 |
| View component | A separable part of a view: a diagram, a table, a paragraph. A view is made of one or more, and one component may sit in several views. | 3.19, 5.2.8, 6.8 |
| Model kind | A category of model with its conventions (language, notation, technique). It governs a model-based view component. | 3.15, 5.2.8, 8.2 |
| Legend | Informal documentation of conventions. It guides the reader of a view component, and is the only governor of one that isn't a model. | 3.19 note, 5.2.8, 6.8 |
| View method | Guidance for building, reading or analysing a view. | 5.2.10, 8.3 |
| Correspondence | A relation, with a name, that links AD elements to each other: refinement, composition, traceability, consistency, dependency. | 3.11, 5.2.11, 6.9.2 |
| Correspondence method | A rule a correspondence must satisfy. An AD records whether each one holds, or its violations. | 5.2.11, 6.9.3, A.6 |
| Architecture decision, rationale | A choice about the architecture, and the reasoning for it. | 5.2.12, 6.10 |

Three words collide with Reparo's and 29148's:

- **Actor** (an `ACT-nn`) is someone or something that uses Reparo. A **stakeholder** has an
  interest in it. The Model provider is an actor and part of the environment; whoever implements
  the Backend is a stakeholder and no actor. A viewpoint lists stakeholders.
- **Product perspective** is a 29148 section title. A **stakeholder perspective** is the 42010
  concept above. Neither implies the other.
- **View** names the whole (viewpoint applied to Reparo); a diagram is a **view component** of it.

## Terms the 2011 edition used

Write the 2022 term. Most 42010 material online still uses the 2011 one.

| 2011 | 2022 | Why |
| --- | --- | --- |
| system-of-interest | entity of interest (EoI) | The subject need not be a system. |
| architecture framework | architecture description framework (ADF) | Sets it apart from evaluation frameworks. |
| architecture model | view component | Part of a view may not be a model. |
| correspondence rule | correspondence method | Generalised (A.6). |
| a viewpoint governs exactly one view | a viewpoint governs one or more views | |
| aspect and perspective only in notes | aspect and stakeholder perspective are defined, and required of an AD (6.3, 6.5) and a viewpoint (8.1) | |
| a view is made of models | a view is made of view components, each governed by a model kind or a legend | |
| conformance for an AD, a framework, an ADL, a viewpoint | the same four plus a model kind (clause 4) | |
| operations on views | view methods | |

The Foreword lists the changes. A correspondence may now also relate whole ADs (3.11 note 1).

## What a viewpoint states

Clause 8.1 asks a viewpoint's specification to include or reference:

1. the **concerns** it frames, one or more;
2. the **aspects** related to those concerns, one or more;
3. the **stakeholders** who hold those concerns. Inside an AD these are its actual stakeholders,
   where a reusable viewpoint lists typical ones (8.1 note 1);
4. its **model kinds** and **legends**. Each legend must help a reader interpret the view
   components it documents;
5. the **correspondence methods** that relate its views and their view components;
6. **sources** of information about the viewpoint;
7. any **stakeholder perspectives** associated with it. None is a valid answer.

It should also name its view methods (8.1, 8.3). Annex B.2 is a fuller template, with a name and
an overview first. A viewpoint needs a **name**, since each view must identify the viewpoint that
governs it (6.7 b).

A viewpoint holds conventions. A sentence about Reparo ("the Database belongs to the Backend")
belongs to the view.

## What a view contains

Clauses 6.7 and 6.8 ask each view to include or reference:

1. the identification of its **governing viewpoint**;
2. one or more **view components** that together address every concern the viewpoint frames. A
   view may cover part of the EoI (6.7 note 3);
3. for each view component, its **governing model kind**, or a legend when it has none;
4. **known issues** against the viewpoint: open questions, exceptions, deviations from the model
   kind or legend (6.7 d and note 2);
5. identifying information and a **version**, as the project defines them, for the view and each
   view component.

The view follows its viewpoint's conventions. Several diagrams that share concerns and conventions
are view components of one view: the class model's overview and per-subsystem diagrams are one
view, and so are the scenarios' sequence diagrams. Write one viewpoint for them, once.

## Applied lightly

42010 has no conformance levels. Clause 4 lets five things claim conformance, each against its own
clause: an AD (clause 6), an ADF (7.1), an ADL (7.2), a viewpoint (8.1) and a model kind (8.2).
It says tailoring is "neither required nor permitted" for a claim. It sets no minimum per AD
element either: the requirements attach to those five specifications, and the only general
requirement on an AD element is that it is identified or named (3.4).

So *lightly* means:

- **Kept in full**: § What a viewpoint states and § What a view contains, and the correspondences
  between views. The version is the git history of the `.sdoc` and `.puml` files.
- **Dropped**: the AD-level requirements of clause 6. No statement of the AD's purpose, no AD-wide
  list of stakeholders, concerns, perspectives and aspects with their associations, no consistency
  analysis, no decisions and rationale inside the document (decisions are ADRs).
- **Wording**: the views "follow the concepts of ISO/IEC/IEEE 42010:2022" or "apply it lightly".
  Reserve "conforms to" for a single viewpoint, and only when every item of 8.1 is present.

When someone asks for a conforming AD, or the design layer gets an architecture description of
its own, read [`FULL-AD.md`](FULL-AD.md) for what clause 6 adds.

## Naming model kinds

A model kind is named by its language, the language's version, and the diagram type, in the
language's own words. The reference to the language definition is what meets 8.2: a model kind
may be specified by pointing at an existing language (B.2.9).

| Model kind | Reference |
| --- | --- |
| C4 system context diagram | The C4 model, https://c4model.com |
| C4 container diagram | The C4 model |
| UML 2.5.1 class diagram | OMG UML 2.5.1, formal/2017-12-05 |
| UML 2.5.1 sequence diagram | OMG UML 2.5.1 |

- A view keeps Reparo's title (Containers view); its model kind takes C4's name (container
  diagram).
- PlantUML is the tool and the diagram is a view component. Name neither as the model kind:
  "a C4 container diagram, drawn in PlantUML" names all three in the right roles.
- C4 fixes the abstractions and leaves the notation free, so the legend carries it. The
  C4-PlantUML key (`SHOW_LEGEND()`) is part of the legend; the viewpoint's legend line states what
  the key leaves out, such as what an arrow means and what a tag like "not built yet" marks.
- UML fixes its notation. A UML viewpoint's legend lists only Reparo's own conventions, such as
  stereotypes or which attributes are shown.
- A paragraph of prose in a view is a view component with no model kind. The viewpoint's legend
  covers it by saying what the prose is for.

## Correspondences

A correspondence has a **name**, its **participants** (AD elements, by UID or by name) and the
**method** that governs it, if any (6.9.2). Its form is free: a sentence, a list, a matrix (A.6).
Record each one in a Correspondences list after the views, outside any view (6.7 example 2), and
link to it from the participating views. A relation mentioned only in a view's prose is not yet
recorded.

A correspondence method is a checkable rule, stated in the viewpoint that needs it (8.1 f) and
judged in the list: it holds, or its violations are named (6.9.3). Known inconsistencies between
views are always recorded (6.9.1).

For a C4 container diagram that refines a system context diagram, the methods are:

- the boundary in the container diagram is the EoI's box in the context diagram, under the same
  name;
- every person and external system in the container diagram appears in the context diagram under
  the same name;
- every relationship that crosses the boundary carries one of the context diagram's relationships
  with the EoI, and every one of those is carried.

The list entry then reads:

```
- *Containers refines Context.* [LINK: VIEW-CONTAINERS] refines the Reparo system of
  [LINK: VIEW-CONTEXT]. Method: the refinement rules of the Container viewpoint. Holds.
```

Other relations to record the same way as they appear: a requirement's `Parts` value names one
container (traceability); a sequence diagram's lifelines are actors and containers of the
Containers view (consistency); a class in a subsystem diagram is the same class in the overview
(equivalence).

## Viewpoint block

In an `.sdoc` `[TEXT]` node, at the top of the view's section. Every line is required; write
"none" where 8.1 allows it.

```
**Viewpoint: <name>.** <One sentence: what views of this kind show.>

- *Concerns:* <questions the view answers>
- *Aspects:* <structural | behavioural | functional | informational>
- *Stakeholders:* <roles that hold the concerns>
- *Model kind:* <a model kind from § Naming model kinds>, drawn in PlantUML.
- *Legend:* <what the diagram's key doesn't say; what the prose is for>
- *Correspondence methods:* <rules, or a link to the viewpoint that states them, or "none">
- *Stakeholder perspectives:* <perspectives, or "none">
- *Sources:* <the language's reference; an ADR if one chose this viewpoint>

<The view: what is true of Reparo, then the diagram.>

.. image:: _assets/<name>.svg
   :alt: <view title> of Reparo

*Known issues:* <deviations from the viewpoint, open questions, or "none">
```

A second view under the same viewpoint replaces the block with
`**Viewpoint:** [LINK: <UID of the section that states it>].`

## Review

A view passes when each of these is true:

- every item of § What a viewpoint states and § What a view contains is present, or says "none";
- the viewpoint's stakeholders are stakeholders, and its sentences are conventions;
- each concern is answered by something visible in a view component;
- each diagram follows its model kind and legend, and every deviation is a known issue;
- every relation to another view is in the correspondence list, with its method judged;
- the diagrams agree with each other and with the prose, or the disagreement is recorded;
- every term is the 2022 one.
