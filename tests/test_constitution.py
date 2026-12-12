"""Check installed instructions and case traceability. No visual verdict is computed."""
from __future__ import annotations

import hashlib
import json
import re
import unittest
from urllib.parse import urlsplit

from test_tools import ROOT, validator


SKILL = ROOT / "skills/ui-spec"
DOCS = ROOT / "docs/constitution"
SOURCES = ROOT / "docs/evidence/v1.24.0/constitution-sources.json"
ARTICLES = [f"C{i:02d}" for i in range(1, 13)]


class ConstitutionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rules = (SKILL / "CONSTITUTION.md").read_text(encoding="utf-8")
        cls.casebook = (DOCS / "CASES.md").read_text(encoding="utf-8")
        cls.evidence = json.loads(SOURCES.read_text(encoding="utf-8"))

    def test_binding_read_and_decision_points_stay_in_the_bundle(self):
        self.assertIn("skills/ui-spec/CONSTITUTION.md", validator.REQUIRED)
        entry = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        reading = entry.split("## Reading contract", 1)[1].split("### Eight common", 1)[0]
        self.assertIn("](CONSTITUTION.md) in full before design work", reading)
        self.assertIn("specialist design brief", reading)
        for ref in ("workflow", "principles", "verification"):
            text = (SKILL / "references" / (ref + ".md")).read_text(encoding="utf-8")
            self.assertIn("](../CONSTITUTION.md)", text, ref)
        for route in re.findall(r"\]\(([^)#]+)", self.rules):
            with self.subTest(route=route):
                path = (SKILL / route).resolve()
                self.assertTrue(path.is_relative_to(SKILL.resolve()) and path.is_file())

    def test_article_map_and_chinese_summary(self):
        rationale = (DOCS / "README.md").read_text(encoding="utf-8")
        self.assertEqual(re.findall(r"^### (C\d+) ", self.rules, re.M), ARTICLES)
        self.assertEqual(re.findall(r"^\| (C\d+) ", rationale, re.M), ARTICLES)
        self.assertEqual(re.findall(r"^## (C\d+) ", self.casebook, re.M), ARTICLES)
        self.assertIn("A clean result still has to be good", self.rules)
        self.assertIn("Keep a justified difference", self.rules)
        self.assertIn("Missing evidence leaves a question open", self.rules)

    def test_each_comparison_and_counterexample_has_its_sources(self):
        evidence = self.evidence
        expected = [a + suffix for a in ARTICLES for suffix in "abcd"]
        expected.extend("X" + a[1:] for a in ARTICLES)
        rows = [line for line in self.casebook.splitlines() if re.match(r"^\| C\d+", line)]
        self.assertEqual(len(rows), len(expected))
        self.assertEqual(set(evidence["cases"]), set(expected))
        cited = set()
        for key, line in zip(expected, rows):
            label, first, second, test = [cell.strip() for cell in line.strip("|").split("|")]
            self.assertEqual(label, key.replace("X", "C"))
            self.assertTrue(first and second and test)
            with self.subTest(key=key):
                sides = [first, second] if key.startswith("C") else [second]
                for side in sides:
                    self.assertRegex(side, r"\]\[f-[\w-]+\]|\]\(\.\./\.\./docs/")
                ids = evidence["cases"][key]
                self.assertTrue(ids)
                self.assertCountEqual(re.findall(r"\]\[f-([\w-]+)\]", line),
                                      [i for i in ids if i in evidence["figures"]])
                for identifier in ids:
                    cited.add(identifier)
                    if identifier in evidence["figures"]:
                        source = evidence["figures"][identifier]["source"]
                        self.assertIn("][s-" + source + "]", line)
                    else:
                        path = evidence["repository"][identifier]["path"]
                        self.assertIn("](../../" + path + ")", line)
        self.assertEqual(cited, set(evidence["figures"]) | set(evidence["repository"]))

    def test_public_figure_identities_and_bibliography(self):
        refs = re.findall(r"^\[([fs]-[\w-]+)\]: <([^>]+)>$", self.casebook, re.M)
        self.assertEqual(len(dict(refs)), len(refs))
        articles = self.evidence["sources"]
        figures = self.evidence["figures"]
        self.assertEqual(set(articles), {r["source"] for r in figures.values()})
        self.assertEqual(len({s["url"] for s in articles.values()}), 45)
        self.assertEqual(len({s["sha256"] for s in figures.values()}), 120)
        expected = {}
        for prefix, registry in (("s-", articles), ("f-", figures)):
            for key, item in registry.items():
                url = urlsplit(item["url"])
                self.assertTrue(url.scheme == "https" and url.hostname)
                if prefix == "f-":
                    self.assertRegex(item["sha256"], r"^[0-9a-f]{64}$")
                expected[prefix + key] = item["url"]
        self.assertEqual(dict(refs), expected)
        self.assertNotIn("![", self.casebook)

    def test_historical_observations_are_locally_inspectable(self):
        evidence = self.evidence["repository"]
        self.assertEqual(len({row["path"] for row in evidence.values()}), 11)
        for key, item in evidence.items():
            with self.subTest(key=key):
                path = (ROOT / item["path"]).resolve()
                self.assertTrue(path.is_relative_to((ROOT / "docs").resolve()))
                self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), item["sha256"])


if __name__ == "__main__":
    unittest.main()
