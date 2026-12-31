"""Exercise generated records and deliberately broken copies in memory."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "tests/fixtures/sample-record.json"
SCRIPT = ROOT / "skill" / "paper-sense" / "scripts" / "validate.py"
sys.path.insert(0, str(SCRIPT.parent))
from stages import run
from validate import check_method, measure


class RecordTests(unittest.TestCase):
    def setUp(self):
        import contextlib
        import io
        with tempfile.TemporaryDirectory() as temp, contextlib.redirect_stdout(io.StringIO()):
            folder = Path(temp)
            for name, data in json.loads(FIXTURE.read_text()).items():
                (folder / (name + ".json")).write_text(json.dumps(data))
            for phase in ("assess", "review", "publish"):
                run(phase, folder)
            self.data = json.loads((folder/"final/evidence.json").read_text(encoding="utf-8"))
            self.brief = (folder/"final/research-brief.md").read_text(encoding="utf-8")

    def check(self, error=None):
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / "evidence.json").write_text(json.dumps(self.data))
            (Path(folder) / "research-brief.md").write_text(self.brief, encoding="utf-8")
            run = subprocess.run([sys.executable, str(SCRIPT), "--current", folder],
                                 capture_output=True, text=True)
            if error:
                self.assertEqual(run.returncode, 1)
                self.assertIn(error, run.stderr)
            else:
                self.assertEqual(run.returncode, 0, run.stderr)

    def test_resources_after_core(self):
        self.brief = self.brief.replace("## Research Resources", "## Appendix")
        self.check("misordered")

    def test_no_extra_opening_verdict(self):
        self.brief = self.brief.replace("### At a Glance", "### At a Glance\n\n### Why Cover This?")
        self.check("misordered")

    def test_independent_counts(self):
        core, resources, counts = measure(self.brief)
        self.assertEqual(measure(self.brief + " extra words")[:2], (core, resources + 2))
        self.assertEqual(measure(self.brief.replace("The authors propose", "[Label text](https://example.invalid) The authors propose")), (core, resources, counts))
        self.assertEqual(measure(self.brief.replace("The authors propose", "In summary the authors propose"))[:2], (core + 2, resources))

    def test_current_fixture(self):
        self.check()

    def test_detached_branch(self):
        self.data["argument"][-1]["depends_on"].pop()
        self.check("Disconnected argument")

    def test_cycle(self):
        self.data["argument"][0]["depends_on"] = ["A3"]
        self.check("Unknown depends_on")

    def test_missing_scale(self):
        del self.data["questions"]["field"]
        self.check("questions.field")

    def test_missing_reason(self):
        del self.data["editorial"]["review"]
        self.check("editorial.review")

    def test_decision_drift(self):
        self.data["editorial"]["text"] = "A different judgement."
        self.check("Editorial text mismatch")

    def test_orphan_source(self):
        self.data["evidence"][0]["source"] = "S404"
        self.check("Unknown source")

    def test_unsupported_citation(self):
        def index(key):
            return {row["id"]: row for row in self.data[key]}
        decisions = index("decisions")
        next(iter(decisions.values()))["text"] += " [Unrelated](https://example.invalid/)"
        with self.assertRaisesRegex(ValueError, "Undeclared citation"):
            check_method(self.data, self.brief, index("assessments"), decisions,
                         index("sources"), index("evidence"))

    def selected(self):
        return next(item for item in self.data["candidates"] if item["selected"])

    def test_linked_lead(self):
        self.assertIn("S1", self.selected()["sources"])
        self.check()

    def test_thematic(self):
        self.selected()["relation"] = "thematic"
        self.check("Unsupported lead")

    def test_provenance(self):
        del self.data["sources"][-1]["relationship"]
        self.check("source relationship")

    def test_unlinked_lead(self):
        self.data["context"]["reporting"][0]["sources"] = ["OTHER"]
        self.check("Candidate sources mismatch")


if __name__ == "__main__":
    unittest.main()
