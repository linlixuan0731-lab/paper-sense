"""Check bilingual publication with synthetic content only."""
import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]/"skill"/"paper-sense"
sys.path.insert(0,str(ROOT/"scripts"))
from validate import check_run, count_words

class Rendering(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder=Path(tmp.name)/"final"
        sample = json.loads((ROOT.parents[1]/"tests/fixtures/sample-record.json").read_text())
        self.x = sample["research"]
        self.copy = sample["copy"]

    def publish(self):
        from stages import run
        folder = self.folder.parent
        self.folder = folder / "final"
        for name, data in [("research", self.x), ("copy", self.copy)]:
            (folder / (name + ".json")).write_text(json.dumps(data))
        with contextlib.redirect_stdout(io.StringIO()):
            for phase in ("assess", "review", "publish"):
                run(phase, folder)
            check_run(self.folder, True)
        return (self.folder/"research-brief.md").read_text(encoding="utf-8")

    def test_chinese(self):
        self.x["language"]="zh"
        self.x["leads"][0][0]="能用于日常生活吗？"
        self.copy["sections"]["findings"]=["证据有限。{C1} 仍需核查。{C2}"]
        self.assertIn("**证据有限。** 仍需核查。 [S1]",self.publish())
        self.assertEqual(count_words("研究 DNA 123。 [S1](https://example.org)","zh"),4)

    def test_no_overwrite(self):
        self.publish()
        with self.assertRaises(ValueError):
            self.publish()

    def test_optional(self):
        self.x["leads"]=[]
        self.copy["lead_copy"]=[]
        self.assertNotIn("Further Reporting Directions",self.publish())

    def test_wrong_evidence(self):
        self.copy["sections"]["glance"]=["Wrong source.{C1:E2}"]
        with self.assertRaises(ValueError):
            self.publish()
        self.assertFalse(self.folder.exists())

    def test_unsupported_lead(self):
        self.x["leads"][0][1]="thematic"
        with self.assertRaises(ValueError):
            self.publish()
        self.assertFalse(self.folder.exists())
