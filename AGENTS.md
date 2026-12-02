# Agent notes

ReparoSpecs: Reparo's specs. Today it holds the requirements, one software requirements
specification (SRS) for the whole system, following ISO/IEC/IEEE 29148:2018, written in StrictDoc
with PlantUML diagrams. The design layer comes later. Why the spec has a repo of its own: home's
ADR 0004. Shared language, cross-repo decisions, skills and cross-repo work live in the private home
repo, [ReparoHome](https://github.com/TunixR/ReparoHome), cloned next to this one as
`../ReparoHome`.

## Issue tracker

GitHub Issues on `TunixR/ReparoSpecs`, driven with `gh`. Maps, decision tickets and specs live in
home; only this repo's implementation tickets live here. Home's `docs/agents/issue-tracker.md` says
where each kind of issue goes and how children link across repos. This repo has no labels of its
own: don't apply triage roles (`ready-for-agent` and the rest) or `wayfinder:*` here. Work
integrates on `main`, each change through a PR the owner reviews.

## Domain

- Vocabulary: home's `GLOSSARY.md` binds the spec. Use its terms, and its class names in the class
  model. Link to a term; never restate its definition.
- Decisions: home's `docs/adr/`; a decision that binds only this repo goes in `docs/adr/` here.
- The robot contract: the backend's `ARCHITECTURE.md` "Robot protocol"
  (https://github.com/TunixR/Reparo, `develop`) and home's `GLOSSARY.md` are its only sources. A
  requirement on the wire references them and never restates a message or field.

## Scope

The SRS covers Reparo as its actors use it: the Backend, the Frontend, and a Bridge described
independently of any Platform (what any Bridge must do). It states what the system does, never how
Python does it: it is the parity target of the Rust port, `ReparoRust`.

- **Out: internal tooling.** Evals (the Eval connection included), seeding, migrations, health and
  configuration.
- **Reverse-engineered.** The code and its tests are the evidence: `Reparo` on `develop` for the
  Backend, each Bridge's repo for the Bridge's side. The backend's `REQUIREMENTS.md`,
  `ARCHITECTURE.md` and `TECH_DEBT.md` are inputs, never evidence.
- **Implied Frontend needs.** A Frontend need an existing feature implies (login, for one) is a
  requirement with `Status` `Not implemented`.
- **Wishes.** An unbuilt wish goes in `WISHLIST.md`, plain markdown that StrictDoc doesn't read,
  labelled with its old `REQ-F/NF-xxx` id. It enters the SRS as a fresh requirement when it is
  picked up.

## Elements

| Id | Element | SRS section |
| --- | --- | --- |
| `SN-nn` | Stakeholder need | Purpose |
| `ACT-nn` | Actor | User characteristics and Product perspective |
| `SC-nnn` | Operational scenario | Product functions |
| `FR-nnn` | Functional requirement | Functions |
| `IR-nnn` | External interface requirement | External interfaces |
| `QR-nnn` | Quality requirement | Performance, usability and system attributes |
| `DR-nnn` | Data requirement | Logical database |
| `DC-nnn` | Design constraint | Design constraints |
| `TC-nnn` | Test case | Verification |

- **Ids** are numbered per type across the whole SRS, carry no name suffix, and are never reused: a
  removed element's id stays retired. No old id carries over.
- **Subsystems** are sections of the Functions chapter, with no id: Accounts and sessions, Robot
  keys, Recovery (the Bridge's side included), Recovery configuration, Traces.
- **Actors**: User, Administrator (inherits from User), Robot, Process author, Model provider,
  Object storage, Telemetry collector. There is no Operator.

## Fields

`docs/reparo.sgra` is the grammar: each element type's fields and relation roles. Every element has
a `UID` and a short `TITLE`.

- **Stakeholder needs**: `Statement`, the `Stakeholders` it serves (Process author, User,
  Administrator), an optional `Rationale`.
- **Actors**: `Kind` (Person or System), `Description`, and *Inherits from* another actor.
- **Requirements** (`FR`, `IR`, `QR`, `DR`, `DC`):
  - `Statement`: one "shall" sentence in 29148 syntax ([condition] subject shall action [object]
    [constraint]).
  - `Rationale`.
  - `Parts`: one or more of Backend, Frontend, Bridge.
  - `Status`: `Implemented` or `Not implemented`, one value for the whole system, set by hand.
    `Implemented` means every listed Part does it.
  - `Evidence`: the repo and test that prove it; required when `Implemented`. It is the only trace
    from the spec to code.
  - `Review`: `Proposed` or `Accepted`. Agents write `Proposed`; the owner sets `Accepted`.
  - `Characteristic`, on a `QR` only: its ISO/IEC 25010:2023 characteristic and sub-characteristic.
- **Quality requirements** are cross-cutting qualities, each holding across the whole system.
  A quality of one feature or endpoint is that feature's `FR`.
- **Scenarios**: Preconditions, Main flow, Alternative flows, Postconditions, and a sequence
  diagram across containers. Each *serves* at least one `SN` and *involves* its actors; every `FR`
  *realises* at least one `SC`.
- **Test cases** take ISO/IEC/IEEE 29119-3:2021's fields: Objective, Preconditions, Inputs,
  Expected results, and *verifies* links to requirements. They stay implementation-neutral: the
  code tests that perform one are named in its requirements' `Evidence`.

The SRS has no priority, difficulty, version or author fields, and no user stories, UI interaction
requirements or per-test diagrams.

## Diagrams

PlantUML draws every diagram, in UML notation.

- **Architecture views**: C4 Context and Containers, under Product perspective, linked to each
  other. Each has a short viewpoint (stakeholders, concerns, model kind, legend), following
  ISO/IEC/IEEE 42010:2022 lightly.
- **Class model**: one UML model with attributes and cardinalities, drawn as an overview plus one
  diagram per subsystem. A `DR` states each rule the diagram can't show.
- **Files**: a diagram's `.puml` sits in `docs/_assets/`, and an `.sdoc` embeds it as
  `.. image:: _assets/<name>.svg`. `scripts/render.sh` renders the SVG; it is never committed.
- **Matrices** (`SN`×`SC`, `ACT`×`SC`, and requirements × `TC`) are generated from StrictDoc's
  export, never written by hand.

## Files

- `docs/srs.sdoc` is the SRS's frame: the 29148 outline, with the stakeholder needs, actors and
  architecture views in place. Its sections carry `SRS-…` and `VIEW-…` UIDs for `[LINK: <UID>]`.
- A subsystem's elements go in one fragment per chapter it adds to,
  `docs/<subsystem>-<chapter>.sdoc`, the chapter being `scenarios` (under Product functions),
  `functions`, `data` (under Logical database) or `tests` (under Verification). A fragment has
  `ROOT: False`, the subsystem's name as `TITLE`, and is included where its chapter is with
  `[DOCUMENT_FROM_FILE]`. `IR`, `QR` and `DC` go straight into their sections of `srs.sdoc`.
- Every `.sdoc` sits flat in `docs/` and imports the grammar with `IMPORT_FROM_FILE: reparo.sgra`:
  StrictDoc imports a grammar only from the importing file's own folder.

## Tooling

`scripts/render.sh` renders the diagrams, exports the HTML to `output/html/index.html`, then runs
`scripts/check_spec.py`, which checks the rules StrictDoc can't: id formats, each relation's target
type, the relations each type must have, and `Evidence` on `Implemented`. CI
(`.github/workflows/render.yml`) runs the checker's tests and the same script, and uploads the
site as the `spec-html` artifact. Rendering needs `java` 17+, `curl` and `uv`, and the script pins
the StrictDoc and PlantUML versions. StrictDoc reads `docs/**` only (`strictdoc_config.py`). The
checkers need `python3` 3.10+: `python3 -m unittest discover -s scripts` runs their tests.

The 29148:2018 edition is pinned. Its third edition was at DIS ballot in late 2026; the SRS is
checked against it once it is published.

## Skills

`.agents/reparo-skills` is a submodule of home's generated `skills` branch. `.agents/skills`
holds one link per shared skill (`<name> -> ../reparo-skills/<name>`) and this repo's own skills,
and `.claude/skills` links to it. Edit shared skills only in home; this repo picks them up, links
included, when it merges a bump PR. Add a skill only this repo needs as a folder in
`.agents/skills`; it wins over a shared skill of the same name. Clone with
`git clone --recurse-submodules https://github.com/TunixR/ReparoSpecs.git`, or fill it later with
`git submodule update --init`.

## Commits

Commit messages and PR titles are `type(scope)!: what`: `scripts/commit_format.py` checks them
in the `commit-msg` hook (enable it once per clone with `git config core.hooksPath .githooks`) and
in the PR-title CI job (`.github/workflows/pr-title.yml`). Types: `feat`, `fix`, `refactor`,
`perf`, `test`, `docs`, `build`, `ci`, `chore`, `revert`. `!` marks a breaking change. The
summary is imperative and lowercase, with no final period. The scope is optional; leave it out for
a cross-cutting change. Example: `docs(robot-keys): add the Robot key requirements`.

The scopes below are the whole list; the checker reads it from this section.

- `srs`: the SRS's frame: its outline and grammar, introduction, stakeholder needs, actors,
  architecture views, class model overview and verification matrices
- `accounts`: the Accounts and sessions subsystem
- `robot-keys`: the Robot keys subsystem
- `recovery`: the Recovery subsystem, the Bridge's side included
- `recovery-config`: the Recovery configuration subsystem
- `traces`: the Traces subsystem
- `wishlist`: `WISHLIST.md`
- `adr`: `docs/adr/`
- `agents`: `AGENTS.md`, `CLAUDE.md`, `.claude/` (other than `skills`)
- `skills`: the skills submodule, the links to it and this repo's own skills
- `ci`: `.github/`, `.githooks/`, `scripts/`, `strictdoc_config.py`
