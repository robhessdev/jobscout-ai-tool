"""Offline checks of the checked-in skill resources, not AI behavior."""
import csv
import re
import unittest
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "jobscout-ai-tool"


def rows(path):
    with path.open(newline="", encoding="utf-8") as source:
        return list(csv.reader(source))


class PackageTests(unittest.TestCase):
    def test_entry_metadata_and_references(self):
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(text.startswith("---\n"))
        metadata = text.split("---", 2)[1]
        self.assertRegex(metadata, r"(?m)^name: jobscout-ai-tool$")
        self.assertRegex(metadata, r"(?m)^description: .+")
        self.assertTrue((SKILL / "agents/openai.yaml").is_file())
        for name in ("intake", "workroom", "outreach", "sources"):
            target = f"references/{name}.md"
            self.assertIn("(" + target + ")", text)
            self.assertTrue((SKILL / target).is_file())

    def test_local_markdown_links_resolve_inside_repo(self):
        links = 0
        for path in ROOT.rglob("*.md"):
            if ".git" in path.parts:
                continue
            for href in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                if href.startswith(("#", "http://", "https://")):
                    continue
                target = (path.parent / href.split("#", 1)[0]).resolve()
                self.assertTrue(target.is_relative_to(ROOT), f"{path}: {href}")
                self.assertTrue(target.exists(), f"{path}: {href}")
                links += 1
        self.assertGreater(links, 8)

    def test_csv_template_and_fictional_copy(self):
        template = rows(SKILL / "assets/tracker.csv")
        example = rows(ROOT / "examples/fictional-tracker.csv")
        self.assertEqual(len(template), 1, "Template must start blank")
        self.assertEqual(template[0], example[0])
        self.assertEqual(len(template[0]), len(set(template[0])))
        self.assertTrue(all(len(row) == len(template[0]) for row in example))
        entries = [dict(zip(example[0], row)) for row in example[1:]]
        ids = [row["opportunity_id"] for row in entries]
        self.assertEqual(len(ids), len(set(ids)), "Example must not duplicate openings")
        for entry in entries:
            self.assertEqual(urlsplit(entry["canonical_url"]).hostname, "example.invalid")
            self.assertTrue(entry["receipt_or_note"].startswith("Fictional;"))
            self.assertFalse(any(cell.startswith(("=", "+", "-", "@")) for cell in entry.values()))
        by_id = {r["opportunity_id"]: r for r in entries}
        self.assertEqual(by_id["B-1"]["status"], "Ready for review")
        self.assertEqual(by_id["C-1"]["payment_type"], "gift card")
        self.assertEqual(by_id["C-1"]["status"], "Rejected")
        self.assertEqual(by_id["C-1"]["estimated_effective_pre_tax"], "")
        self.assertEqual(by_id["A-1"]["status"], "Closed")

    def test_example_cash_math(self):
        with (ROOT / "examples/fictional-tracker.csv").open(newline="", encoding="utf-8") as source:
            b = next(r for r in csv.DictReader(source) if r["opportunity_id"] == "B-1")
        gross, expense, hours = map(float, re.search(r"\((\d+)-(\d+)\)/(\d+)h", b["basis_and_costs"]).groups())
        shown = float(re.search(r"USD (\d+)/hour", b["estimated_effective_pre_tax"]).group(1))
        self.assertEqual(shown, (gross - expense) / hours)
        self.assertEqual(gross / hours, 20, "Reimbursed variant")

    def test_fixtures_and_rubric_have_same_unique_ids(self):
        fixtures = (ROOT / "tests/FIXTURES.md").read_text(encoding="utf-8")
        rubric = (ROOT / "tests/ACCEPTANCE.md").read_text(encoding="utf-8")
        a = re.findall(r"(?m)^## (F\d{2}) ", fixtures)
        b = re.findall(r"(?m)^\| (F\d{2}) \|", rubric)
        self.assertEqual(a, [f"F{i:02d}" for i in range(1, 11)])
        self.assertEqual(a, b)


if __name__ == "__main__":
    unittest.main()
