from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTRACT = ROOT / "docs/method/domain-language.md"
SKILL = ROOT / "skills/using-ariad/SKILL.md"
GLOSSARY = ROOT / "docs/project-templates/docs/project/glossary/index.md"
IDENTITY = ROOT / "docs/project-templates/docs/project/briefing/identity-and-purpose.md"
BRIEFING_INDEX = ROOT / "docs/project-templates/docs/project/briefing/index.md"


class DomainLanguageContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.contract = CONTRACT.read_text(encoding="utf-8")
        cls.skill = SKILL.read_text(encoding="utf-8")
        cls.glossary = GLOSSARY.read_text(encoding="utf-8")

    def test_accepted_new_term_updates_the_current_owner_in_the_same_cycle(self):
        self.assertIn("Navigator acceptance is required before adding a canonical term", self.contract)
        self.assertIn("update the glossary in the same work cycle", self.contract)
        self.assertIn("The glossary owns the definition and boundary", self.contract)

    def test_tentative_term_remains_in_exploration(self):
        self.assertIn("Tentative terminology belongs in the owning Exploratory Story", self.contract)
        self.assertIn("must not appear in the current glossary as accepted truth", self.contract)
        self.assertIn("Promotion from Exploration into the current glossary happens only after Navigator acceptance", self.contract)

    def test_redefinition_requires_navigator_acceptance(self):
        self.assertIn("or changing an accepted term's name, definition, or boundary", self.contract)
        self.assertIn("This applies to redefinitions even when code or a specification already uses the proposed meaning", self.contract)

    def test_glossary_code_conflict_is_surfaced(self):
        self.assertIn("Compare the glossary with relevant code", self.contract)
        self.assertIn("name each source and the conflicting meanings", self.contract)
        self.assertIn("Do not silently choose the glossary, code", self.contract)

    def test_glossary_specification_conflict_is_surfaced(self):
        self.assertIn("specifications, project docs, and current Navigator language", self.contract)
        self.assertIn("Do not silently choose the glossary, code, specification", self.contract)
        self.assertIn("keeps the conflict visible in active work", self.contract)

    def test_non_domain_implementation_term_is_excluded(self):
        self.assertIn("Do not add ordinary implementation vocabulary", self.contract)
        self.assertIn("`RetryPolicy` does not need a glossary entry when it is only the name of a class", self.contract)

    def test_duplicate_definition_is_replaced_by_a_link(self):
        self.assertIn("should link to that owner instead of copying the definition", self.contract)
        self.assertIn("store the definition once", self.contract)

    def test_using_ariad_routes_the_contract_without_an_extra_skill(self):
        self.assertIn("](" + "references/method/domain-language.md" + ")", self.skill)
        self.assertIn("This is base Ariad behavior; it does not depend on another skill", self.skill)
        self.assertFalse((ROOT / "skills/modeling-domain-language").exists())

    def test_default_template_has_one_lean_glossary_owner(self):
        identity = IDENTITY.read_text(encoding="utf-8")
        index = BRIEFING_INDEX.read_text(encoding="utf-8")
        self.assertNotIn("## Glossary", identity)
        self.assertIn("[glossary](../glossary/index.md)", identity)
        self.assertIn("[Glossary](../glossary/index.md)", index)
        for field in ("Use when:", "Do not use for:", "Avoid:", "Example:", "Detail:"):
            self.assertIn(field, self.glossary)
        self.assertIn("remove unused lines rather than leaving empty fields", self.glossary)


if __name__ == "__main__":
    unittest.main()
