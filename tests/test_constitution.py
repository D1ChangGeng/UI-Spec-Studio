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
ARTICLES = [f"C{i:02d}" for i in range(1, 19)]


class ConstitutionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rules = (SKILL / "CONSTITUTION.md").read_text(encoding="utf-8")
        cls.products = (DOCS / "PRODUCTS.md").read_text(encoding="utf-8")
        cls.critiques = (DOCS / "COUNTEREXAMPLES.md").read_text(encoding="utf-8")
        cls.studies = json.loads((SOURCES.parent / "workspaces/sources.json").read_text(encoding="utf-8"))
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
        self.assertEqual(re.findall(r"^## (C\d+) ", self.casebook, re.M), ARTICLES[:12])
        self.assertEqual(re.findall(r"^## (C\d+) ", self.critiques, re.M), ARTICLES[12:])
        self.assertIn("A clean result still has to be good", self.rules)
        self.assertIn("Keep a justified difference", self.rules)
        self.assertIn("Missing evidence leaves a question open", self.rules)

    def test_each_comparison_and_counterexample_has_its_sources(self):
        evidence = self.evidence
        expected = [a + suffix for a in ARTICLES[:12] for suffix in "abcd"]
        expected.extend("X" + a[1:] for a in ARTICLES[:12])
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


    def test_product_samples_and_sources(self):
        data = self.studies
        named = ["Linear", "Notion", "Claude Code", "ChatGPT", "Google Antigravity",
                 "T3 Code", "TradingView"]
        products = data["products"]
        self.assertEqual([products[f"P{i:02d}"]["name"] for i in range(1, 8)], named)
        self.assertEqual(len({item["name"] for item in products.values()}), 18)
        self.assertEqual(len({s["url"] for s in data["sources"].values()}), 29)
        figures = data["figures"]
        self.assertEqual(len({s["sha256"] for s in figures.values()}), 58)
        old = {s["sha256"] for s in self.evidence["figures"].values()}
        self.assertEqual(len(old & {s["sha256"] for s in figures.values()}), 4)
        self.assertEqual(figures["ch-1"]["sample_seconds"], [2, 9, 15, 22, 27, 31, 36, 41])
        expected = {}
        for group, prefix in (("figures", "i-"), ("sources", "s-")):
            for key, record in data[group].items():
                url = urlsplit(record["url"])
                self.assertTrue(url.scheme == "https" and url.hostname)
                expected[prefix + key] = record["url"]
                if group == "figures":
                    self.assertRegex(record["sha256"], r"^[0-9a-f]{64}$")
                    self.assertIn(record["source"], data["sources"])
        refs = re.findall(r"^\[([is]-[\w-]+)\]: <([^>]+)>$", self.products, re.M)
        self.assertEqual(len(refs), len(expected))
        self.assertEqual(dict(refs), expected)
        self.assertEqual(set(re.findall(r"\]\[([is]-[\w-]+)\]", self.products)), set(expected))
        self.assertNotIn("![", self.products)
        observed = set()
        for product, item in products.items():
            with self.subTest(product=product):
                section = self.products.split(f'<a id="{product.lower()}"></a>')[1].split('<a id=')[0]
                self.assertIn(f"{product} {item['name']} ", section)
                self.assertTrue(item["figures"])
                self.assertCountEqual(re.findall(r"\]\[i-([\w-]+)\]", section), item["figures"])
                self.assertEqual(set(item["articles"]), set(re.findall(r"\bC\d\d\b", section)))
                self.assertLessEqual(set(item["articles"]), set(ARTICLES))
                self.assertTrue(set(item["sources"]) <= set(data["sources"]))
                for figure in item["figures"]:
                    self.assertIn(figures[figure]["source"], item["sources"])
                    observed.add(figure)
        self.assertEqual(observed, set(figures))

    def test_experiment_critiques_and_archival_identity(self):
        data = self.studies
        cases = data["critiques"]
        expected = [a + s for a in ARTICLES[12:] for s in "ab"]
        self.assertEqual(re.findall(r"^### (C\d+[ab]) ", self.critiques, re.M), expected)
        self.assertEqual(set(cases), set(expected))
        used = set()
        for name, case in cases.items():
            text = self.critiques.split(f"### {name} ")[1].split("\n##")[0]
            self.assertTrue(case["products"] and case["local"])
            self.assertEqual(re.findall(r"PRODUCTS.md#(p\d+)", text),
                             [p.lower() for p in case["products"]])
            self.assertTrue(set(case["products"]) <= set(data["products"]))
            for key in case["local"]:
                row = data["local"][key]
                path = (ROOT / row["path"]).resolve()
                self.assertIn("](../../" + row["path"] + ")", text)
                self.assertTrue(path.is_relative_to((ROOT / "docs").resolve()))
                self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), row["sha256"])
                used.add(key)
        self.assertEqual(used, set(data["local"]))
        self.assertEqual(len({v["path"] for v in data["local"].values() if v["path"].endswith(".png")}), 21)

    def test_isolation_trial_records_both_widths_and_control_loss(self):
        directory = SOURCES.parent / "workspaces"
        trial = json.loads((directory / "geometry.json").read_text(encoding="utf-8"))
        self.assertEqual(trial["fixture"], "examples/product-intent")
        for name, digest in trial["inputs"].items():
            self.assertEqual(hashlib.sha256((ROOT / trial["fixture"] / name).read_bytes()).hexdigest(), digest)
        seen = set()
        for row in trial["rows"]:
            sample = f"{row['variant']}-{row['width']}.png"
            self.assertIn("workspaces/" + sample, self.critiques)
            self.assertEqual(row["mode"] is None, row["variant"] == "lost-mode")
            self.assertTrue(row["progress"] == 1 and row["draftRetained"])
            self.assertEqual((row["focusPending"], row["focusAfterStop"]), ("question", "question"))
            seen.add(sample)
        self.assertEqual(len(seen), 6)
        self.assertEqual(seen | {"geometry.json"}, set(self.studies["probe"]))
        for name, digest in self.studies["probe"].items():
            self.assertEqual(hashlib.sha256((directory / name).read_bytes()).hexdigest(), digest)
        for width, gain in ((390, 56), (1280, 0)):
            rows = {r["variant"]: r for r in trial["rows"] if r["width"] == width}
            self.assertEqual(set(rows), {"original", "less-copy", "lost-mode"})
            full, less = rows["original"], rows["less-copy"]
            self.assertEqual(less["thread"]["height"] - full["thread"]["height"], gain)
            self.assertEqual(less["mode"]["x"] == full["mode"]["x"], width == 390)
            self.assertEqual(less["entry"]["y"], full["entry"]["y"])

    def test_cross_product_review_routes_both_ways(self):
        guide = (SKILL / "references/scenario-routing.md").read_text(encoding="utf-8")
        review = (DOCS / "SOFTWARE.md").read_text(encoding="utf-8")
        self.assertIn("references/scenario-routing.md#compare-neighboring-states", self.rules)
        self.assertIn("## Compare neighboring states", guide)
        self.assertIn("../CONSTITUTION.md#judge-the-software-across-changes", guide)
        self.assertIn("## Judge the software across changes", self.rules)
        references = set(re.findall(r"\]\(PRODUCTS.md#(p\d+)\)", review))
        self.assertEqual(references, {k.lower() for k in self.studies["products"]})
        self.assertEqual(references, set(re.findall(r'<a id="(p\d+)"></a>', self.products)))
        self.assertEqual(set(re.findall(r"\bC\d\d\b", review)), set(ARTICLES))
        for target in re.findall(r"\]\(([^)]+)\)", review):
            url = urlsplit(target)
            if url.scheme:
                self.assertEqual(url.scheme, "https")
                continue
            path = DOCS / url.path if url.path else DOCS / "SOFTWARE.md"
            self.assertTrue(path.exists(), target)
            if url.fragment:
                body = path.read_text(encoding="utf-8")
                self.assertTrue(f'id="{url.fragment}"' in body or any(
                    line.lstrip("# ").lower().replace(" ", "-") == url.fragment
                    for line in body.splitlines() if line.startswith("#")), target)

    def test_reentry_archive_links_observations_to_original_frames(self):
        directory = SOURCES.parent / "reentry"
        trial = json.loads((directory / "reentry.json").read_text(encoding="utf-8"))
        review = (DOCS / "SOFTWARE.md").read_text(encoding="utf-8")
        self.assertEqual(trial["fixture"], "examples/product-intent")
        self.assertEqual(trial["scriptSha256"], hashlib.sha256((ROOT / "tools/probe_reentry.py").read_bytes()).hexdigest())
        for name, digest in trial["inputs"].items():
            self.assertEqual(hashlib.sha256((ROOT / trial["fixture"] / name).read_bytes()).hexdigest(), digest)
        images = {}
        for run in trial["runs"]:
            for event in run["events"]:
                if "image" not in event:
                    continue
                name = event["image"]
                self.assertNotIn(name, images)
                payload = (directory / name).read_bytes()
                self.assertEqual(hashlib.sha256(payload).hexdigest(), event["sha256"])
                self.assertEqual(payload[:8], b"\x89PNG\r\n\x1a\n")
                self.assertEqual(int.from_bytes(payload[16:20], "big"), run["width"])
                self.assertEqual(int.from_bytes(payload[20:24], "big"), run["height"])
                images[name] = event["sha256"]
        self.assertEqual(len(images), 8)
        self.assertEqual(set(images), {p.name for p in directory.glob("*.png")})
        self.assertEqual(set(images), set(re.findall(r"/reentry/([\w-]+\.png)", review)))

    def test_reentry_archive_separates_identity_and_keyboard_evidence(self):
        # These assertions audit the recorded experiment. The probe itself accepts changed behavior.
        trial = json.loads((SOURCES.parent / "reentry/reentry.json").read_text(encoding="utf-8"))
        self.assertEqual(len(trial["runs"]), 6)
        markers = trial["markers"]
        for width in (390, 1280):
            runs = {r["case"]: r["events"] for r in trial["runs"] if r["width"] == width}
            reads = {case: {e["row"]: e for e in events if e["action"] == "reopen"}
                     for case, events in runs.items()}
            self.assertEqual(set(reads), {"single", "second", "same-title"})
            for events in runs.values():
                reload_at = [i for i, event in enumerate(events) if event["action"] == "reload"]
                self.assertEqual(len(reload_at), 1)
                self.assertEqual({e["row"] for e in events[reload_at[0]:] if e["action"] == "reopen"}, {"A", "B"})
            entry = reads["single"]["A"]
            self.assertEqual(entry["body"], markers["A"])
            self.assertEqual(reads["second"]["B"]["body"], markers["B"])
            default = reads["single"]["B"]["body"]
            self.assertNotIn(default, markers.values())
            self.assertEqual(reads["second"]["A"]["body"], default)
            self.assertEqual(reads["same-title"]["A"]["body"], default)
            self.assertEqual(reads["same-title"]["B"]["body"], markers["A"])
            saved = [e for e in runs["same-title"] if e["action"] == "save"]
            self.assertEqual([(e["row"], e["title"]) for e in saved], [("A", reads["single"]["B"]["title"])])
            after = next(e for e in runs["single"] if e["action"] == "after-tabs")
            self.assertEqual((entry["focus"], after["focus"]), ("note-title", "save-note"))
            bottom = entry["main"]["y"] + entry["main"]["height"]
            self.assertLess(bottom, entry["save-note"]["y"])
            self.assertLessEqual(after["save-note"]["y"] + after["save-note"]["height"], bottom)
            self.assertGreaterEqual(after["save-note"]["y"], after["main"]["y"])


if __name__ == "__main__":
    unittest.main()
