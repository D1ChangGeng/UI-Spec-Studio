"""Source, routing and packaging checks. Browser and professional judgment have separate evidence."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
import tarfile
import tempfile
import unittest
import zipfile

from source_continuity import runtime_v123
from test_tools import ROOT, package, validator


LEDGER = Path("docs/evidence/v1.24.0/continuity.json")
SKILL = Path("skills/ui-spec")
ENTRY = (SKILL / "SKILL.md").as_posix()
SPECIALTIES = {
    "scenario-routing", "application-patterns", "domain-conventions", "adaptive-design",
    "interaction-contracts", "frontend-engineering", "quality-recovery",
}


def digest(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


class ApplicationContinuityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ledger = json.loads((ROOT / LEDGER).read_text(encoding="utf-8"))

    def test_exact_release_delta_and_inverse(self):
        ledger = self.ledger
        self.assertEqual(ledger["baseline_commit"], "1b06e5ef9e40d20943e28afb96df602c18289bfc")
        self.assertEqual(ledger["prior_runtime_version"], "1.23.0")
        self.assertEqual(ledger["candidate_version"], "1.24.0")
        self.assertEqual((ROOT / "VERSION").read_text().strip(), "1.24.0")
        self.assertEqual(set(validator.APPLICATION), SPECIALTIES)
        before = ledger["files"]
        added = ledger["added_files"]
        self.assertEqual((len(before), len(added)), (42, 8))
        self.assertEqual({r["path"] for r in added},
                         {f"skills/ui-spec/references/{name}.md" for name in SPECIALTIES}
                         | {"skills/ui-spec/CONSTITUTION.md"})
        actual = {p.relative_to(ROOT).as_posix() for p in package.source_files(ROOT)
                  if p.is_relative_to(ROOT / SKILL)}
        self.assertEqual(len(actual), 50)
        self.assertEqual({r["path"] for r in before + added}, actual)
        extended = {f"skills/ui-spec/references/{name}.md"
                    for name in (*validator.COMMON, "integration")}
        for row in before + added:
            rel = row["path"]
            with self.subTest(path=rel):
                current = (ROOT / rel).read_bytes()
                self.assertEqual((digest(current), len(current)), (row["current_sha256"], row["current_bytes"]))
                if row in added:
                    with self.assertRaisesRegex(ValueError, "Unknown or duplicate"):
                        runtime_v123(ROOT, rel)
                    continue
                original = runtime_v123(ROOT, rel)
                self.assertEqual((digest(original), len(original)), (row["prior_sha256"], row["prior_bytes"]))
                if rel in extended:
                    self.assertEqual(row["disposition"], "insertions-only")
                    self.assertTrue(row["inverse_edits"])
                    self.assertTrue(all(edit["prior_text"] == "" for edit in row["inverse_edits"]))
                elif rel == ENTRY:
                    # Only the activation description and version scalar are replaced.
                    removed = "".join(edit["prior_text"] for edit in row["inverse_edits"])
                    self.assertEqual([line.split(":")[0].strip() for line in removed.splitlines()],
                                     ["description", "version"])
                else:
                    self.assertEqual(original, current)
                    self.assertEqual(row["inverse_edits"], [])

    def test_historical_evidence_and_original_identity(self):
        frozen = {r["path"]: r["sha256"] for r in self.ledger["historical_evidence_unchanged"]}
        self.assertEqual(len(frozen), 20)
        prior = "docs/evidence/v1.23.0/continuity.json"
        self.assertEqual(frozen[prior], "ff508c5147e334ff18794ea8cee2094aa7a16256ffe40212f5e0dd3bbef04c5a")
        for path, expected in frozen.items():
            self.assertEqual(digest((ROOT / path).read_bytes()), expected, path)
        original = json.loads((ROOT / prior).read_text(encoding="utf-8"))
        for row in original["files"] + original["added_files"]:
            self.assertEqual(digest(runtime_v123(ROOT, row["path"])), row["current_sha256"], row["path"])

    def test_patch_recovery_rejects_content_drift(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / LEDGER).parent.mkdir(parents=True)
            (root / LEDGER).write_bytes((ROOT / LEDGER).read_bytes())
            (root / SKILL).mkdir(parents=True)
            entry = (ROOT / ENTRY).read_bytes()
            patched = entry.replace(b'version: "1.24.0"', b'version: "1.24.12"', 1)
            (root / "VERSION").write_text("1.24.12\n", encoding="utf-8")
            (root / ENTRY).write_bytes(patched)
            self.assertEqual(runtime_v123(root, ENTRY), runtime_v123(ROOT, ENTRY))
            (root / ENTRY).write_bytes(patched + b"Unreviewed\n")
            with self.assertRaisesRegex(ValueError, "Current source differs"):
                runtime_v123(root, ENTRY)

    def test_zip_and_installer_deliver_the_same_sources(self):
        with tempfile.TemporaryDirectory() as temp:
            outputs = package.build(ROOT, Path(temp), include_evidence=False)
            with zipfile.ZipFile(outputs[1]) as archive, tarfile.open(outputs[2]) as installer:
                payload = "package/payload/skill/"
                names = [item.name[len(payload):] for item in installer if item.name.startswith(payload)]
                self.assertEqual(len(names), 50)
                self.assertCountEqual(("ui-spec/" + name for name in names), archive.namelist())
                for name in names:
                    expected = (ROOT / SKILL / name).read_bytes()
                    self.assertEqual(archive.read("ui-spec/" + name), expected, name)
                    self.assertEqual(installer.extractfile(payload + name).read(), expected, name)


class ApplicationRoutingTests(unittest.TestCase):
    def test_decisions_reachable_from_entry_and_responsible_methods(self):
        # Check navigability, including the routes used by workers reading common references.
        entry = (ROOT / ENTRY).read_text(encoding="utf-8")
        self.assertIn("](references/scenario-routing.md)", entry)
        routes = {
            "scenario-routing": SPECIALTIES - {"scenario-routing"},
            "analysis": {"scenario-routing", "application-patterns", "domain-conventions"},
            "workflow": {"scenario-routing", "frontend-engineering", "quality-recovery"},
            "component-sourcing": {"scenario-routing"},
            "principles": {"adaptive-design"},
            "visual-assets": {"adaptive-design"},
            "content-design": {"domain-conventions", "interaction-contracts"},
            "interaction-and-variants": {"interaction-contracts", "adaptive-design"},
            "integration": {"frontend-engineering", "interaction-contracts"},
            "verification": {"quality-recovery"},
        }
        for name, expected in routes.items():
            body = (ROOT / SKILL / "references" / (name + ".md")).read_text(encoding="utf-8")
            links = set(re.findall(r"\]\(([\w-]+)\.md(?:#[^)]*)?\)", body))
            self.assertFalse(expected - links, f"{name} is missing {expected - links}")

    def test_feedback_keeps_materially_different_decisions(self):
        # Content regression anchors. These never predict what an agent will choose.
        source = (ROOT / SKILL / "references/interaction-contracts.md").read_text(encoding="utf-8")
        choices = {
            "Immediate local result": "directly",
            "First read": "skeleton",
            "Unknown shape": "indeterminate",
            "Refresh of still-valid data": "retain safe content",
            "Real total": "units",
            "Stream or partial results": "incomplete",
            "Long-running durable job": "job identity",
            "Entire task truly unavailable": "recovery",
            "Transport failure": "reconcile",
        }
        for condition, consequence in choices.items():
            with self.subTest(condition=condition):
                row, = [line for line in source.splitlines() if line.startswith("| " + condition)]
                self.assertIn(consequence, row.split("|")[2])


if __name__ == "__main__":
    unittest.main()
