"""Checks the SRS rules StrictDoc's grammar can't (AGENTS.md -> Elements, Fields, Domain).

Reads StrictDoc's JSON export, which `scripts/render.sh` writes to output/json/index.json and then
passes here. StrictDoc itself already rejects an unknown field, choice value or relation role, a
missing required field, and a link to a UID that doesn't exist. Also reads the .sdoc and .puml
sources under docs/ for names home's glossary avoids.

Standard library only, so it runs on any Python 3.10+.
"""

from __future__ import annotations

import json
import re
import sys
from collections.abc import Iterator
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"
REQUIREMENTS = ("FR", "IR", "QR", "DR", "DC")
DIGITS = {"SN": 2, "ACT": 2}
"""Digits in each element type's id; every other type has 3."""

# Each relation role, and the element types its target may be.
TARGETS = {
    "Serves": ("SN",),
    "Involves": ("ACT",),
    "Inherits from": ("ACT",),
    "Realises": ("SC",),
    "Derives from": ("SN",),
    "Relies on": ("FR", "DR"),
    "Verifies": REQUIREMENTS,
}
# Roles each element type must carry at least once. A DC may come from a standard, a regulation or
# a project limitation instead of a need, so its Rationale names the source and the role is optional.
REQUIRED_ROLES = {
    "SC": ("Serves", "Involves"),
    "FR": ("Realises", "Derives from"),
    "IR": ("Derives from",),
    "QR": ("Derives from",),
    "DR": ("Derives from",),
    "TC": ("Verifies",),
}
# Names home's glossary avoids, in prose or as a class name. Matched whole and ignoring case.
AVOIDED = ("Secret Event", "Logged event", "LoggedEvent", "EventPerformance")
AVOIDED_PATTERN = re.compile(r"\b(" + "|".join(map(re.escape, AVOIDED)) + r")\b", re.IGNORECASE)


def elements(nodes: list[dict]) -> Iterator[dict]:
    """Every node of a document tree that has a UID, depth first."""
    for node in nodes:
        if node.get("UID") and node.get("_NODE_TYPE") not in ("SECTION", "TEXT"):
            yield node
        yield from elements(node.get("NODES", []))


def methods(node: dict) -> list[str]:
    """A requirement's verification methods; StrictDoc exports a MultipleChoice as one string."""
    return [method.strip() for method in node.get("VERIFICATION", "").split(",") if method.strip()]


def check(export: dict) -> list[str]:
    """Problems in a StrictDoc JSON export; empty when the SRS keeps every rule."""
    found: dict[str, dict] = {}
    for document in export["DOCUMENTS"]:
        for node in elements(document.get("NODES", [])):
            found.setdefault(node["UID"], node)

    verified = {
        relation["VALUE"]
        for node in found.values()
        if node["_NODE_TYPE"] == "TC"
        for relation in node.get("RELATIONS", [])
        if relation.get("ROLE") == "Verifies"
    }

    problems: list[str] = []
    for uid, node in found.items():
        kind = node["_NODE_TYPE"]
        digits = DIGITS.get(kind, 3)
        if not re.fullmatch(rf"{kind}-\d{{{digits}}}", uid):
            problems.append(f"{uid}: a {kind} id is {kind}-{'n' * digits}")

        roles: dict[str, list[str]] = {}
        for relation in node.get("RELATIONS", []):
            role, target = relation.get("ROLE"), relation["VALUE"]
            roles.setdefault(role, []).append(target)
            allowed = TARGETS.get(role)
            target_kind = found.get(target, {}).get("_NODE_TYPE")
            if allowed is not None and target_kind not in allowed:
                problems.append(
                    f"{uid}: {role!r} must point at {' or '.join(allowed)}, "
                    + f"not {target} ({target_kind})"
                )
            if role == "Verifies" and target in found and "Test" not in methods(found[target]):
                problems.append(f"{uid}: verifies {target}, whose verification method isn't Test")
        for role in REQUIRED_ROLES.get(kind, ()):
            if role not in roles:
                problems.append(f"{uid}: a {kind} needs at least one {role!r} relation")

        if kind in REQUIREMENTS and node.get("STATUS") == "Implemented":
            if not node.get("EVIDENCE", "").strip():
                problems.append(f"{uid}: an Implemented requirement needs EVIDENCE")
        if kind in REQUIREMENTS and "Test" in methods(node) and uid not in verified:
            problems.append(f"{uid}: a requirement verified by Test needs a TC that verifies it")
    return problems


def avoided_terms(sources: dict[str, str]) -> list[str]:
    """Each use of a name the glossary avoids, by source path and line."""
    return [
        f"{path}:{number}: {match.group(0)!r} is a term the glossary avoids"
        for path, text in sources.items()
        for number, line in enumerate(text.splitlines(), 1)
        for match in AVOIDED_PATTERN.finditer(line)
    ]


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print(f"usage: {Path(sys.argv[0]).name} <strictdoc json export>", file=sys.stderr)
        return 2
    problems = check(json.loads(Path(argv[0]).read_text(encoding="utf-8")))
    sources = sorted([*DOCS.glob("*.sdoc"), *DOCS.glob("_assets/*.puml")])
    problems += avoided_terms(
        {str(path.relative_to(DOCS.parent)): path.read_text(encoding="utf-8") for path in sources}
    )
    for problem in problems:
        print(f"spec: {problem}", file=sys.stderr)
    if problems:
        print("See AGENTS.md -> Elements, Fields and Domain.", file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
