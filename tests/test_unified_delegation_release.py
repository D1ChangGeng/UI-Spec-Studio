"""Permanent v1.23.0 unified built-in subagent delegation, Antigravity .agents alignment and 10-hop continuity tests."""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tarfile
import tempfile
import unittest

from source_continuity import (
    predecessor_runtime,
    runtime_v116,
    runtime_v1161,
    runtime_v117,
    runtime_v118,
    runtime_v119,
    runtime_v120,
    runtime_v121,
    runtime_v122,
    runtime_v123,
)
from test_tools import ROOT, load

packager = load("package_installer_v123", ROOT / "tools/package_installer.py")

EIGHT_COMMON_REFERENCES = (
    "skills/ui-spec/references/workflow.md",
    "skills/ui-spec/references/analysis.md",
    "skills/ui-spec/references/principles.md",
    "skills/ui-spec/references/component-sourcing.md",
    "skills/ui-spec/references/interaction-and-variants.md",
    "skills/ui-spec/references/verification.md",
    "skills/ui-spec/references/visual-assets.md",
    "skills/ui-spec/references/content-design.md",
)

ROLE_PLAYBOOKS = (
    "skills/ui-spec/references/roles/researcher.md",
    "skills/ui-spec/references/roles/integrator.md",
    "skills/ui-spec/references/roles/challenger.md",
    "skills/ui-spec/references/roles/experience-observer.md",
)

BYTE_LOCKED_HELPERS_AND_ASSETS = (
    "skills/ui-spec/scripts/prepare.py",
    "skills/ui-spec/scripts/structural_records.py",
    "skills/ui-spec/scripts/check_manifest.py",
    "skills/ui-spec/scripts/check_design_evidence.py",
    "skills/ui-spec/scripts/check_file_integrity.py",
    "skills/ui-spec/scripts/find_resources.py",
    "skills/ui-spec/assets/design-coverage-categories.json",
    "skills/ui-spec/assets/resource-catalog.json",
    "skills/ui-spec/assets/templates/manifest.json",
    "skills/ui-spec/assets/templates/design-evidence.json",
    "skills/ui-spec/references/resource-catalog.md",
)


def sha256_bytes(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def norm_ws(text: str) -> str:
    return re.sub(r"\s+", " ", text.strip().lower())


class UnifiedDelegationContinuityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ledger = json.loads(
            (ROOT / "docs/evidence/v1.23.0/continuity.json").read_text(encoding="utf-8")
        )

    def test_exact_42_file_inventory_and_dispositions(self):
        successor = json.loads((ROOT / "docs/evidence/v1.24.0/continuity.json").read_text(encoding="utf-8"))
        current = {row["path"] for row in successor["files"]}
        prior_declared = [row["path"] for row in self.ledger["files"]]
        added_declared = [row["path"] for row in self.ledger["added_files"]]
        self.assertEqual(len(prior_declared), 38)
        self.assertEqual(len(added_declared), 4)
        self.assertEqual(sorted(added_declared), sorted(ROLE_PLAYBOOKS))
        self.assertEqual(current, set(prior_declared) | set(added_declared))
        self.assertEqual(len(current), 42)
        modified = [row for row in self.ledger["files"] if row["disposition"] != "unchanged"]
        unchanged = [row for row in self.ledger["files"] if row["disposition"] == "unchanged"]
        self.assertEqual(
            sorted(row["path"] for row in modified),
            [
                "skills/ui-spec/SKILL.md",
                "skills/ui-spec/references/delegation.md",
                "skills/ui-spec/references/integration.md",
            ],
        )
        self.assertEqual(len(unchanged), 35)

    def test_ten_hop_reverse_continuity_chain_reconstructs_cleanly(self):
        self.assertEqual(self.ledger["prior_runtime_version"], "1.22.0")
        self.assertEqual(self.ledger["candidate_version"], "1.23.0")
        for row in self.ledger["added_files"]:
            live = runtime_v123(ROOT, row["path"])
            with self.subTest(added=row["path"]):
                self.assertEqual(sha256_bytes(live), row["current_sha256"])
                self.assertEqual(len(live), row["current_bytes"])
                with self.assertRaises(ValueError):
                    runtime_v122(ROOT, row["path"])

        for row in self.ledger["files"]:
            rel = row["path"]
            with self.subTest(path=rel):
                live = runtime_v123(ROOT, rel)
                self.assertEqual(sha256_bytes(live), row["current_sha256"])
                self.assertEqual(len(live), row["current_bytes"])
                prior_v122 = runtime_v122(ROOT, rel)
                self.assertEqual(sha256_bytes(prior_v122), row["prior_sha256"])
                self.assertEqual(len(prior_v122), row["prior_bytes"])
                if rel == "skills/ui-spec/references/delegation.md":
                    # Introduced in v1.21.0; verify through v1.21.0.
                    self.assertGreater(len(runtime_v121(ROOT, rel)), 0)
                    continue
                for fn in (
                    runtime_v121,
                    runtime_v120,
                    runtime_v119,
                    runtime_v118,
                    runtime_v117,
                    runtime_v1161,
                    runtime_v116,
                    predecessor_runtime,
                ):
                    restored = fn(ROOT, rel)
                    self.assertIsInstance(restored, bytes)
                    self.assertGreater(len(restored), 0)

    def test_eight_common_refs_and_helpers_remain_byte_identical_to_v122(self):
        by_path = {row["path"]: row for row in self.ledger["files"]}
        for rel in (*EIGHT_COMMON_REFERENCES, *BYTE_LOCKED_HELPERS_AND_ASSETS):
            with self.subTest(path=rel):
                self.assertEqual(runtime_v123(ROOT, rel), runtime_v122(ROOT, rel))
                self.assertEqual(by_path[rel]["disposition"], "unchanged")
                self.assertEqual(by_path[rel]["inverse_edits"], [])

    def test_frozen_historical_evidence_digests_remain_identical(self):
        rows = self.ledger["historical_evidence_unchanged"]
        self.assertEqual(len(rows), 19)
        paths = [row["path"] for row in rows]
        self.assertEqual(len(rows), len(set(paths)))
        self.assertIn("docs/evidence/v1.22.0/continuity.json", paths)
        for row in rows:
            with self.subTest(path=row["path"]):
                self.assertEqual(sha256_bytes((ROOT / row["path"]).read_bytes()), row["sha256"])


class UnifiedDelegationRuntimeContractTests(unittest.TestCase):
    def test_skill_and_delegation_guidance_are_host_neutral_and_builtin_first(self):
        skill_bytes = (ROOT / "skills/ui-spec/SKILL.md").read_bytes()
        self.assertLess(len(skill_bytes), 25_000)
        skill_text = skill_bytes.decode("utf-8")
        frontmatter, body = skill_text.split("---", 2)[1:]
        self.assertIn(f'version: "{(ROOT / "VERSION").read_text().strip()}"', frontmatter)
        body_norm = norm_ws(body)
        self.assertIn("built-in subagents", body_norm)
        self.assertIn("references/roles/", body)
        self.assertIn("references/delegation.md", body)
        for custom_id in ("ui_researcher", "ui_integrator", "ui_challenger", "ui_experience_observer"):
            self.assertNotIn(custom_id, body)

        delegation = (ROOT / "skills/ui-spec/references/delegation.md").read_text(encoding="utf-8")
        del_norm = norm_ws(delegation)
        for token in (
            "built-in",
            "baseline resource rate",
            "quota multiplier",
            "roles/researcher.md",
            "roles/integrator.md",
            "roles/challenger.md",
            "roles/experience-observer.md",
            "direct single-agent equivalence",
        ):
            self.assertIn(token, del_norm)

        # Runtime Skill Markdown bodies must stay in final-state, host-neutral prose without custom agent IDs or version chatter.
        for path in sorted((ROOT / "skills/ui-spec").rglob("*.md")):
            raw = path.read_text(encoding="utf-8")
            check_body = raw.split("---", 2)[2] if path.name == "SKILL.md" else raw
            with self.subTest(path=path.relative_to(ROOT).as_posix()):
                self.assertNotRegex(check_body, r"\bv1\.2[123](?:\.\d+)?\b")
                self.assertNotRegex(check_body, r"\b1\.2[23]\.0\b")
                for forbidden in (
                    "ui_researcher",
                    "ui_integrator",
                    "ui_challenger",
                    "ui_experience_observer",
                    "define_subagent",
                    "invoke_subagent",
                ):
                    self.assertNotIn(forbidden, check_body)

    def test_four_focused_role_references_preserve_full_craft_and_authority_contracts(self):
        common_links = (
            "../workflow.md",
            "../analysis.md",
            "../principles.md",
            "../component-sourcing.md",
            "../interaction-and-variants.md",
            "../verification.md",
            "../visual-assets.md",
            "../content-design.md",
        )
        for rel in ROLE_PLAYBOOKS:
            text = (ROOT / rel).read_text(encoding="utf-8")
            lower = norm_ws(text)
            with self.subTest(role=rel):
                self.assertIn("all eight common references in full", lower)
                self.assertIn("../delegation.md", text)
                self.assertIn("main agent", lower)
                if not rel.endswith("experience-observer.md"):
                    self.assertIn("w1", lower)
                    self.assertIn("w3", lower)
                for link in common_links:
                    self.assertIn(link, text)

        integrator = (ROOT / "skills/ui-spec/references/roles/integrator.md").read_text(encoding="utf-8")
        self.assertIn("../integration.md", integrator)
        self.assertIn("inspected upstream source code", integrator)
        self.assertIn("@layer", integrator)

        researcher = (ROOT / "skills/ui-spec/references/roles/researcher.md").read_text(encoding="utf-8")
        self.assertIn("as final visual surfaces", researcher)
        self.assertIn("Tier 1", researcher)
        self.assertIn("Tier 4", researcher)

        challenger = (ROOT / "skills/ui-spec/references/roles/challenger.md").read_text(encoding="utf-8")
        self.assertIn("../principles.md#diagnostic-generic-ui-and-ai-slop-failure-signatures", challenger)
        self.assertIn("genuinely supports retaining", challenger)

        observer = (ROOT / "skills/ui-spec/references/roles/experience-observer.md").read_text(encoding="utf-8")
        observer_lower = norm_ws(observer)
        self.assertIn("-trial", observer)
        self.assertIn("-post-fix", observer)
        self.assertIn("390px", observer)
        self.assertIn("modify product code", observer_lower)
        self.assertIn("isolated browser contexts", observer_lower)


class UnifiedInstallerAndRetirementTests(unittest.TestCase):
    def test_retired_codex_adapter_absent_and_installer_is_zero_python(self):
        self.assertFalse((ROOT / "integrations/codex").exists())
        registry = json.loads((ROOT / "installer/harnesses.json").read_text(encoding="utf-8"))
        for name, spec in registry["harnesses"].items():
            self.assertNotIn("adapter", spec, f"Unexpected adapter on {name}")
        self.assertEqual(registry["harnesses"]["codex"]["project_skill_dir"], ".agents/skills/ui-spec")
        self.assertEqual(registry["harnesses"]["codex"]["user_skill_dir"], ".agents/skills/ui-spec")
        self.assertEqual(registry["harnesses"]["antigravity"]["project_skill_dir"], ".agents/skills/ui-spec")
        self.assertEqual(registry["harnesses"]["antigravity"]["user_skill_dir"], ".agents/skills/ui-spec")
        self.assertEqual(
            registry["harnesses"]["antigravity"]["legacy_user_shadow_dir"],
            ".gemini/config/skills/ui-spec",
        )
        cli_text = (ROOT / "installer/bin/ui-spec.mjs").read_text(encoding="utf-8")
        self.assertNotIn("child_process", cli_text)
        self.assertNotIn("findPython", cli_text)
        self.assertNotIn("runAdapter", cli_text)

    def test_legacy_codex_modified_config_block_preserves_config_and_roles(self):
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            archive = packager.build_installer(ROOT, base)
            with tarfile.open(archive) as tar:
                tar.extractall(base / "unpacked", **({"filter": "data"} if hasattr(tarfile, "data_filter") else {}))
            cli = base / "unpacked/package/bin/ui-spec.mjs"
            project = base / "codex-modified-block"
            codex_dir = project / ".codex"
            (codex_dir / "agents").mkdir(parents=True)
            role_bytes = b'name = "ui_researcher"\ndescription = "legacy"\n'
            (codex_dir / "agents/ui_researcher.toml").write_bytes(role_bytes)
            orig_block = (
                "\n# >>> UI Spec Studio managed role registrations >>>\n"
                '[agents.ui_researcher]\ndescription = "legacy"\nconfig_file = "agents/ui_researcher.toml"\n'
                "# <<< UI Spec Studio managed role registrations <<<\n"
            )
            edited_cfg = ('model = "user"\n' + orig_block.replace("legacy", "user-edited")).encode("utf-8")
            (codex_dir / "config.toml").write_bytes(edited_cfg)
            (codex_dir / "ui-spec-studio").mkdir(parents=True)
            (codex_dir / "ui-spec-studio/installation.json").write_bytes(
                json.dumps(
                    {
                        "schema_version": 1,
                        "version": "1.22.0",
                        "files": {
                            "agents/ui_researcher.toml": {"sha256": sha256_bytes(role_bytes)},
                        },
                        "registration": {
                            "block": orig_block,
                            "sha256": sha256_bytes(orig_block.encode("utf-8")),
                            "created_file": False,
                        },
                    }
                ).encode("utf-8")
            )
            proc = subprocess.run(
                ["node", str(cli), "install", "--agent", "codex", "--project", str(project)],
                cwd=project,
                capture_output=True,
                text=True,
                encoding="utf-8",
                check=True,
            )
            payload = json.loads(proc.stdout)
            self.assertEqual(payload["result"], "installed")
            cleanup = payload["legacy_codex_cleanup"]
            self.assertEqual(cleanup["removed"], [])
            retained_paths = {item["path"] for item in cleanup["retained"]}
            self.assertEqual(retained_paths, {"config.toml", "agents/ui_researcher.toml"})
            self.assertEqual((codex_dir / "config.toml").read_bytes(), edited_cfg)
            self.assertEqual((codex_dir / "agents/ui_researcher.toml").read_bytes(), role_bytes)

    def test_antigravity_shadow_symlink_unlinks_leaf_without_touching_target(self):
        if os.name != "posix":
            self.skipTest("POSIX symlink test")
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            archive = packager.build_installer(ROOT, base)
            with tarfile.open(archive) as tar:
                tar.extractall(base / "unpacked", **({"filter": "data"} if hasattr(tarfile, "data_filter") else {}))
            cli = base / "unpacked/package/bin/ui-spec.mjs"
            fake_home = base / "home"
            backing = base / "external-backing"
            backing.mkdir(parents=True)
            (backing / "sentinel.txt").write_text("keep-me\n", encoding="utf-8")
            shadow = fake_home / ".gemini/config/skills/ui-spec"
            shadow.parent.mkdir(parents=True)
            shadow.symlink_to(backing, target_is_directory=True)
            env = dict(os.environ, HOME=str(fake_home), USERPROFILE=str(fake_home))
            proc = subprocess.run(
                ["node", str(cli), "install", "--agent", "antigravity", "--global"],
                cwd=base,
                env=env,
                capture_output=True,
                text=True,
                encoding="utf-8",
                check=True,
            )
            payload = json.loads(proc.stdout)
            self.assertEqual(payload["legacy_shadow_removed"], str(shadow))
            self.assertFalse(shadow.exists() or shadow.is_symlink())
            self.assertEqual((backing / "sentinel.txt").read_text(encoding="utf-8"), "keep-me\n")
            self.assertTrue((fake_home / ".agents/skills/ui-spec/SKILL.md").is_file())

    def test_maintainer_docs_and_v123_release_surfaces_are_synchronized(self):
        self.assertIn(b'version: "1.23.0"', runtime_v123(ROOT, "skills/ui-spec/SKILL.md"))
        pkg = json.loads((ROOT / "installer/package.json").read_text(encoding="utf-8"))
        self.assertEqual(pkg["version"], (ROOT / "VERSION").read_text().strip())
        self.assertIn(
            "## Version 1.23: unified built-in subagent delegation and Antigravity .agents alignment",
            (ROOT / "AGENTS.md").read_text(encoding="utf-8"),
        )
        model = (ROOT / "docs/MODEL.md").read_text(encoding="utf-8")
        self.assertIn("UI Spec Studio 1.23", model)
        self.assertRegex(model, r"(?m)^##\s+29\.")
        self.assertIn("## 1.23.0", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"))
        self.assertIn("Version 1.23.0", (ROOT / "docs/releases/v1.23.0.md").read_text(encoding="utf-8"))
        review = (ROOT / "docs/REVIEW-v1.23.0.md").read_text(encoding="utf-8")
        for token in ("CONTENT-INTEGRITY.md", "42", "continuity.json", "references/roles/researcher.md"):
            self.assertIn(token, review)
        for readme in ("README.md", "README.zh-CN.md"):
            text = (ROOT / readme).read_text(encoding="utf-8")
            self.assertIn("docs/REVIEW-v1.23.0.md", text)
            self.assertIn("docs/releases/v1.23.0.md", text)


if __name__ == "__main__":
    unittest.main()
