"""從空白產品目錄測試發布套件與交接命令。"""
import copy
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from urllib.parse import unquote, urlsplit

PLUGIN = Path(__file__).resolve().parents[1] / "plugins" / "hyperhero-workflow"
ANALYSIS = "system-analysis-doc-set"
PLAN = "intent-driven-dev-plan"


class GateSkillsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        cls.installed = Path(temp.name).resolve() / "cache" / "workflow"
        shutil.copytree(PLUGIN, cls.installed)
        cls.product = Path(temp.name) / "product"
        cls.product.mkdir()
        cls.skill = cls.installed / "skills" / ANALYSIS

    def example(self):
        guide = (self.skill / "references/agent-handoff.md").read_text(encoding="utf-8")
        return json.loads(guide.split("```json\n", 1)[1].split("\n```", 1)[0])

    def check(self, records, *options):
        with tempfile.TemporaryDirectory() as folder:
            paths = []
            for i, record in enumerate(records):
                path = Path(folder) / f"work-{i}.json"
                path.write_text(json.dumps(record, ensure_ascii=False), encoding="utf-8")
                paths.append(str(path))
            return subprocess.run([sys.executable, str(self.skill / "scripts/check_work_item.py"),
                                   *options, *paths], cwd=self.product, capture_output=True,
                                  encoding="utf-8", env={**os.environ, "PYTHONUTF8": "1"})

    def test_installed_package(self):
        self.assertEqual([], list(self.product.iterdir()))
        manifest = json.loads((self.installed / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
        self.assertEqual("hyperhero-workflow", manifest["name"])
        skills = self.installed / "skills"
        for name in (ANALYSIS, PLAN, "devteam", "autodev"):
            entry = (skills / name / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn(f"name: {name}\n", entry)
            if name in ("devteam", "autodev"):
                for target in (ANALYSIS, PLAN):
                    self.assertIn(f"../{target}/SKILL.md", entry)
        for name in (ANALYSIS, PLAN):
            for doc in (skills / name).rglob("*.md"):
                for href in re.findall(r"\[[^\]\n]*\]\(([^)\s]+)\)", doc.read_text(encoding="utf-8")):
                    url = urlsplit(href)
                    if not url.scheme and url.path:
                        target = (doc.parent / unquote(url.path)).resolve()
                        self.assertTrue(target.is_relative_to(self.installed), str(target))
                        self.assertTrue(target.is_file(), str(target))
        catalog = (self.skill / "references/work-catalog.md").read_text(encoding="utf-8")
        actual = re.findall(r"^\| ((?:UX|BE)-\d\d) ", catalog, re.M)
        self.assertCountEqual(actual, [f"UX-{n:02}" for n in range(1, 8)] +
                              [f"BE-{n:02}" for n in range(1, 14)])

    def test_draft_and_blocked(self):
        blocked = dict(work_id="OTHER", stage="gate3", scope_status="BLOCKED", blocker="欠缺核准版本")
        self.assertEqual(0, self.check([self.example(), blocked]).returncode)
        self.assertNotEqual(0, self.check([blocked], "--complete-stage", "gate3").returncode)
        del blocked["blocker"]
        self.assertNotEqual(0, self.check([blocked]).returncode)

    def test_stage_specific_evidence(self):
        item = dict(self.example(), scope_status="SCOPE_COMPLETE", packet_id="TASK-17",
                    change_id="approve-request", execution_authorization_ref="decisions.md#task17", acceptance_command="python -m unittest",
                    candidate_revision="build-123")
        entry = dict(kind="product", case="positive", revision="build-123", result="pass", ref="qa/run.json")
        for stage, kinds in (("gate3", ("design", "prototype")), ("gate4", ("plan",))):
            rec = dict(item, stage=stage, evidence=[dict(entry, kind=k) for k in kinds])
            if stage == "gate3":
                rec["evidence"][1]["viewports"] = ["desktop", "tablet", "phone"]
                rec["evidence"].append(dict(rec["evidence"][1], case="negative"))
                two_phone = copy.deepcopy(rec)
                for e in two_phone["evidence"][1:]:
                    e.update(viewports=["phone"], case="positive")
                self.assertNotEqual(0, self.check([two_phone], "--complete-stage", stage).returncode)
            self.assertEqual(0, self.check([rec], "--complete-stage", stage).returncode)
            rec["evidence"].pop()
            self.assertNotEqual(0, self.check([rec], "--complete-stage", stage).returncode)
        item.update(stage="product", evidence=[entry, dict(entry, case="negative")])
        self.assertEqual(0, self.check([item], "--complete-stage", "product").returncode)
        for partial in (dict(kind="prototype"), dict(kind="mock"), dict(revision="older"),
                        dict(case="positive"), dict(result="fail"), dict(result="not_run")):
            with self.subTest(change=partial):
                rec = copy.deepcopy(item)
                rec["evidence"][1].update(partial)
                self.assertNotEqual(0, self.check([rec], "--complete-stage", "product").returncode)
        self.assertNotEqual(0, self.check([dict(item, reviewer=item["owner"])]).returncode)
        self.assertNotEqual(0, self.check([dict(item, write_contract={})]).returncode)
        self.assertNotEqual(0, self.check([dict(item, execution_authorization_ref="")]).returncode)

    def test_requirement_coverage_and_invalid_records(self):
        with tempfile.TemporaryDirectory() as folder:
            ids = Path(folder) / "approved.txt"
            ids.write_text("FR-17\n", encoding="utf-8")
            args = ("--requirements", str(ids))
            self.assertEqual(0, self.check([self.example()], *args).returncode)
            ids.write_text("NFR-1\n", encoding="utf-8")
            run = self.check([self.example()], *args)
            self.assertNotEqual(0, run.returncode)
            self.assertIn("NFR-1", run.stderr)
            self.assertIn("FR-17", run.stderr)
        for records in ([self.example(), self.example()], [dict(self.example(), categories=[{}])], [[]]):
            self.assertNotEqual(0, self.check(records).returncode)


if __name__ == "__main__":
    unittest.main()
