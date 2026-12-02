"""Tests for check_spec.py: `python3 -m unittest discover -s scripts`."""

from __future__ import annotations

import unittest

from check_spec import check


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
        "RELATIONS": [link("Realises", "SC-001")],
        **fields,
    }


class CheckSpec(unittest.TestCase):
    def test_a_well_formed_spec_passes(self) -> None:
        self.assertEqual(check(export(SN, ACT, SC, fr())), [])

    def test_an_id_must_match_its_type_and_digits(self) -> None:
        problems = check(export({"_NODE_TYPE": "SN", "UID": "SN-001"}))
        self.assertEqual(problems, ["SN-001: a SN id is SN-nn"])

    def test_a_relation_must_point_at_its_role_s_type(self) -> None:
        problems = check(export(SN, ACT, SC, fr(RELATIONS=[link("Realises", "SN-01")])))
        self.assertEqual(problems, ["FR-001: 'Realises' must point at SC, not SN-01 (SN)"])

    def test_an_fr_must_realise_a_scenario(self) -> None:
        problems = check(export(SN, ACT, SC, fr(RELATIONS=[])))
        self.assertEqual(problems, ["FR-001: a FR needs at least one 'Realises' relation"])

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


if __name__ == "__main__":
    unittest.main()
