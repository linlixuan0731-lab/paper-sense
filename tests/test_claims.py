import contextlib,io,json,sys,tempfile,unittest
from pathlib import Path
root=Path(__file__).resolve().parents[1]/'skill/paper-sense'
sys.path.insert(0,str(root/'scripts'))
from stages import run
from trace import trace

class Claims(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root=Path(temp.name)
        sample = json.loads((root.parents[1]/"tests/fixtures/sample-record.json").read_text())
        self.x, self.copy = sample["research"], sample["copy"]
        self.final = self.root / "final"

    def apply(self, patch=None):
        for name, data in [("research", self.x), ("copy", self.copy)]:
            (self.root / (name + ".json")).write_text(json.dumps(data))
        with contextlib.redirect_stdout(io.StringIO()):
            run("assess", self.root)
            run("review", self.root)
            p = None
            if patch:
                p = self.root / "changes.json"
                p.write_text(json.dumps(patch))
            run("publish", self.root, p)

    def test_clauses(self):
        self.x['language']='zh'
        self.copy['sections']['glance']=['第一组增加；{C1}另一组减少。{C2}']
        self.apply()
        result=trace(self.final,'另一组')
        self.assertEqual(result['locations'][0]['links'],{'C2':['E2']})
        self.assertEqual(trace(self.final,'headline')['claims'][0]['id'],'C1')

    def test_keys(self):
        self.x['claims']['C1']=dict(zip('claim evidence outcome reason boundary'.split(),self.x['claims']['C1']))
        self.x['context']=dict(zip('search cutoff findings significance reporting_search'.split(),self.x['context']))
        self.apply({'sections':{'limits':['Revised sentence.{C1}']}})
        self.assertEqual(len(trace(self.final,'Revised')['locations']),1)

    def test_stale(self):
        self.apply()
        p=self.final/'research-brief.md'
        p.write_text(p.read_text().replace('Point.','False.'))
        with self.assertRaises(ValueError):
            trace(self.final,'C1')

    def test_wrong(self):
        with self.assertRaises(ValueError):
            self.apply({'headline':'Wrong{C1:E2}'})
        self.assertFalse(self.final.exists())

    def test_locked(self):
        self.apply()
        with self.assertRaises(ValueError):
            self.apply()

    def test_missing(self):
        self.copy['sections']['glance']=['One。Two。{C1}']
        with self.assertRaises(ValueError):
            self.apply()
