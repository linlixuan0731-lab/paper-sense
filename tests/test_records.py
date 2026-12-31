"""Exercise real saved records and deliberately broken copies in memory."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "tests" / "fixtures" / "window-film"
SCRIPT = ROOT / "skill" / "paper-sense" / "scripts" / "validate.py"


class RecordTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((EXAMPLE / "evidence.json").read_text())
        self.brief = (EXAMPLE / "research-brief.md").read_text()

        # Adapt the archived layout in memory, preserving all wording and evidence.
        before, rest = self.brief.split("## Part I — Background")
        terms, rest = rest.split("### The Scientific Context")
        self.brief = before + "## Part I — Understanding the Research\n\n### The Bigger Picture" + rest.replace(
            "## Part II — The Study\n\n### The Research Question\n\n", "").replace(
            "## Part III — Perspective", "## Part II — Assessing the Findings").replace(
            "## Part IV — Discovering the Story", "## Part III — Discovering the Story").replace(
            "## Sources & Further Reading", "## Research Resources" + terms + "### Sources & Further Reading")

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
        import runpy
        measure = runpy.run_path(str(SCRIPT))["measure"]
        core, resources, counts = measure(self.brief)
        self.assertEqual(measure(self.brief + " extra words")[:2], (core, resources + 2))
        self.assertEqual(measure(self.brief.replace("The authors propose", "[Label text](https://example.invalid) The authors propose")), (core, resources, counts))
        self.assertEqual(measure(self.brief.replace("The authors propose", "In summary the authors propose"))[:2], (core + 2, resources))

    def test_adapted_fixture(self):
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
        d = self.data["decisions"][0]
        old = d["text"]
        d["text"] += " [Unrelated](https://example.invalid/)"
        self.brief = self.brief.replace(old, d["text"])
        self.check("Undeclared citation")

    def add_lead(self):
        # Synthetic identifiers and reserved domain test structure only.
        url = "https://example.invalid/archive"
        q = "Where was the reading made?"
        self.data["sources"].append(dict(id="ARCH", title="Mock", access="excerpt", location=url,
                                         role="Test only", relationship="independent context"))
        self.data["context"]["sources"].append("ARCH")
        self.data["evidence"].append(dict(id="EXT", source="ARCH", locator="Mock",
                                         basis="external", finding="Mock", scope="Test"))
        self.data["assessments"].append(dict(id="MOCK", claim="Mock", evidence=["EXT"],
                                            outcome="not assessed", reason="Test", boundary="Mock"))
        text = "Mock observation. [Test](" + url + ")"
        self.data["decisions"].append(dict(id="TEST", claims=["MOCK"], action="include",
                                          text=text, evidence=["EXT"], reason="Test"))
        self.data["candidates"].append(dict(question=q, relation="contextual", selected=True,
                                            sources=["ARCH"], reason="Test"))
        self.data["context"]["reporting"].append(dict(question=q, sources=["ARCH"],
                                                      discovery="Test", connection="Test", insight="Test"))
        self.brief = self.brief.replace("## Research Resources",
            f"### Further Reporting Directions\n\n**{q}** {text}\n\n## Research Resources")

    def test_linked_lead(self):
        self.add_lead()
        self.check()

    def test_thematic(self):
        self.add_lead()
        self.data["candidates"][-1]["relation"] = "thematic"
        self.check("Unsupported lead")

    def test_provenance(self):
        self.add_lead()
        del self.data["sources"][-1]["relationship"]
        self.check("source relationship")

    def test_unlinked_lead(self):
        self.add_lead()
        self.data["context"]["reporting"][0]["sources"] = ["OTHER"]
        self.check("Candidate sources mismatch")


if __name__ == "__main__":
    unittest.main()
