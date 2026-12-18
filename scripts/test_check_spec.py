"""Tests for check_spec.py: `python3 -m unittest discover -s scripts`."""

from __future__ import annotations

import unittest

from check_spec import avoided_terms, check


def export(*nodes: dict) -> dict:
    return {"DOCUMENTS": [{"NODES": [{"_NODE_TYPE": "SECTION", "NODES": list(nodes)}]}]}


def link(role: str, uid: str) -> dict:
    return {"TYPE": "Parent", "VALUE": uid, "ROLE": role}


SN = {"_NODE_TYPE": "SN", "UID": "SN-01"}
ACT = {"_NODE_TYPE": "ACT", "UID": "ACT-01"}
SC = {
    "_NODE_TYPE": "SC",
    "UID": "SC-001",
    "RELATIONS": [link("Serves", "SN-01"), link("Involves", "ACT-01")],
}


def fr(**fields: object) -> dict:
    return {
        "_NODE_TYPE": "FR",
        "UID": "FR-001",
        "STATUS": "Not implemented",
        "VERIFICATION": "Inspection",
        "RELATIONS": [link("Realises", "SC-001"), link("Derives from", "SN-01")],
        **fields,
    }


class CheckSpec(unittest.TestCase):
    def test_a_well_formed_spec_passes(self) -> None:
        self.assertEqual(check(export(SN, ACT, SC, fr())), [])

    def test_an_id_must_match_its_type_and_digits(self) -> None:
        problems = check(export({"_NODE_TYPE": "SN", "UID": "SN-001"}))
        self.assertEqual(problems, ["SN-001: a SN id is SN-nn"])

    def test_a_relation_must_point_at_its_role_s_type(self) -> None:
        relations = [link("Realises", "SN-01"), link("Derives from", "SN-01")]
        problems = check(export(SN, ACT, SC, fr(RELATIONS=relations)))
        self.assertEqual(problems, ["FR-001: 'Realises' must point at SC, not SN-01 (SN)"])

    def test_an_fr_relies_only_on_an_fr_or_a_dr(self) -> None:
        relations = [*fr()["RELATIONS"], link("Relies on", "FR-002")]
        backend = fr(UID="FR-002")
        self.assertEqual(check(export(SN, ACT, SC, backend, fr(RELATIONS=relations))), [])
        relations = [*fr()["RELATIONS"], link("Relies on", "SC-001")]
        self.assertEqual(
            check(export(SN, ACT, SC, fr(RELATIONS=relations))),
            ["FR-001: 'Relies on' must point at FR or DR, not SC-001 (SC)"],
        )

    def test_an_fr_must_realise_a_scenario(self) -> None:
        problems = check(export(SN, ACT, SC, fr(RELATIONS=[link("Derives from", "SN-01")])))
        self.assertEqual(problems, ["FR-001: a FR needs at least one 'Realises' relation"])

    def test_a_requirement_must_derive_from_a_need(self) -> None:
        qr = {"_NODE_TYPE": "QR", "UID": "QR-001", "STATUS": "Not implemented"}
        self.assertEqual(
            check(export(SN, qr)), ["QR-001: a QR needs at least one 'Derives from' relation"]
        )
        self.assertEqual(check(export(SN, {**qr, "RELATIONS": [link("Derives from", "SN-01")]})), [])

    def test_every_requirement_but_a_dc_must_derive_from_a_need(self) -> None:
        for kind in ("IR", "DR"):
            node = {"_NODE_TYPE": kind, "UID": f"{kind}-001", "STATUS": "Not implemented"}
            self.assertEqual(
                check(export(node)), [f"{kind}-001: a {kind} needs at least one 'Derives from' relation"]
            )

    def test_a_test_case_must_verify_a_requirement(self) -> None:
        self.assertEqual(
            check(export({"_NODE_TYPE": "TC", "UID": "TC-001"})),
            ["TC-001: a TC needs at least one 'Verifies' relation"],
        )

    def test_a_test_case_verifies_only_a_requirement_verified_by_test(self) -> None:
        tc = {"_NODE_TYPE": "TC", "UID": "TC-001", "RELATIONS": [link("Verifies", "FR-001")]}
        self.assertEqual(
            check(export(SN, ACT, SC, fr(), tc)),
            ["TC-001: verifies FR-001, whose verification method isn't Test"],
        )

    def test_a_design_constraint_may_come_from_outside_the_needs(self) -> None:
        dc = {"_NODE_TYPE": "DC", "UID": "DC-001", "STATUS": "Not implemented"}
        self.assertEqual(check(export(dc)), [])

    def test_a_requirement_verified_by_test_needs_a_test_case(self) -> None:
        problems = check(export(SN, ACT, SC, fr(VERIFICATION="Inspection, Test")))
        self.assertEqual(
            problems, ["FR-001: a requirement verified by Test needs a TC that verifies it"]
        )
        tc = {"_NODE_TYPE": "TC", "UID": "TC-001", "RELATIONS": [link("Verifies", "FR-001")]}
        self.assertEqual(check(export(SN, ACT, SC, fr(VERIFICATION="Test"), tc)), [])

    def test_a_scenario_must_serve_a_need_and_involve_an_actor(self) -> None:
        problems = check(export({"_NODE_TYPE": "SC", "UID": "SC-001"}))
        self.assertEqual(len(problems), 2)

    def test_an_implemented_requirement_needs_evidence(self) -> None:
        problems = check(export(SN, ACT, SC, fr(STATUS="Implemented")))
        self.assertEqual(problems, ["FR-001: an Implemented requirement needs EVIDENCE"])
        self.assertEqual(
            check(export(SN, ACT, SC, fr(STATUS="Implemented", EVIDENCE="Reparo: tests/x.py"))),
            [],
        )


class AvoidedTerms(unittest.TestCase):
    def test_a_source_must_not_use_a_term_the_glossary_avoids(self) -> None:
        sources = {
            "docs/a.sdoc": "Mask each Secret Task.\nMask each secret event.",
            "docs/_assets/b.puml": "class Event\nclass LoggedEvent\nclass EventPerformance",
            "docs/c.sdoc": "A Logged event is kept.",
        }
        self.assertEqual(
            avoided_terms(sources),
            [
                "docs/a.sdoc:2: 'secret event' is a term the glossary avoids",
                "docs/_assets/b.puml:2: 'LoggedEvent' is a term the glossary avoids",
                "docs/_assets/b.puml:3: 'EventPerformance' is a term the glossary avoids",
                "docs/c.sdoc:1: 'Logged event' is a term the glossary avoids",
            ],
        )


if __name__ == "__main__":
    unittest.main()
