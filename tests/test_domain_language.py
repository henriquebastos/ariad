from __future__ import annotations

import importlib.util
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTRACT = ROOT / "docs/method/domain-language.md"
MEMORY_CLOSURE = ROOT / "docs/method/memory-closure.md"
SKILL = ROOT / "skills/using-ariad/SKILL.md"
GLOSSARY = ROOT / "docs/project-templates/docs/project/glossary/index.md"
IDENTITY = ROOT / "docs/project-templates/docs/project/briefing/identity-and-purpose.md"
BRIEFING_INDEX = ROOT / "docs/project-templates/docs/project/briefing/index.md"
AUDIT = ROOT / "skills/upgrading-ariad/scripts/audit.py"

BOUNDARY_FIELDS = ("Use when:", "Do not use for:")


def load_audit():
    spec = importlib.util.spec_from_file_location("audit", AUDIT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def headings(text: str) -> list[str]:
    return re.findall(r"^#{1,6}\s+(.+?)\s*$", text, re.MULTILINE)


class DomainLanguageContractTests(unittest.TestCase):
    """The domain-language contract, templates, and upgrade audit agree on one glossary owner."""

    @classmethod
    def setUpClass(cls):
        cls.contract = CONTRACT.read_text(encoding="utf-8")
        cls.skill = SKILL.read_text(encoding="utf-8")
        cls.glossary = GLOSSARY.read_text(encoding="utf-8")
        cls.audit = load_audit()

    def test_contract_and_audit_name_the_same_default_owner(self):
        self.assertEqual(self.audit.GLOSSARY_PATH, self.audit.GLOSSARY_DIR + "/index.md")
        self.assertIn(f"`{self.audit.GLOSSARY_DIR}/`", self.contract)
        self.assertEqual(GLOSSARY.relative_to(ROOT / "docs/project-templates").as_posix(), self.audit.GLOSSARY_PATH)

    def test_contract_keeps_every_operating_protocol_phase(self):
        found = headings(self.contract)
        for phase in ("What belongs in the glossary", "Lean entry form", "Operating protocol",
                      "Read and retrieve", "Propose", "Accept", "Update", "Surface conflicts", "Close"):
            self.assertIn(phase, found)

    def test_memory_closure_promotes_language_into_the_contract_owner(self):
        self.assertIn(f"`{self.audit.GLOSSARY_DIR}/`", MEMORY_CLOSURE.read_text(encoding="utf-8"))

    def test_contract_example_uses_the_template_boundary_fields(self):
        for field in BOUNDARY_FIELDS:
            self.assertIn(field, self.contract)
            self.assertIn(field, self.glossary)

    def test_using_ariad_routes_the_contract_without_an_extra_skill(self):
        self.assertIn("](references/method/domain-language.md)", self.skill)
        self.assertFalse((ROOT / "skills/modeling-domain-language").exists())

    def test_default_template_has_one_lean_glossary_owner(self):
        identity = IDENTITY.read_text(encoding="utf-8")
        index = BRIEFING_INDEX.read_text(encoding="utf-8")
        self.assertNotIn("Glossary", headings(identity))
        self.assertIn("[glossary](../glossary/index.md)", identity)
        self.assertIn("[Glossary](../glossary/index.md)", index)
        self.assertIn("remove unused lines rather than leaving empty fields", self.glossary)


if __name__ == "__main__":
    unittest.main()
