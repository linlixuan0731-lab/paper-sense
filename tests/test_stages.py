import sys,io,json,contextlib,tempfile,unittest
from pathlib import Path
root=Path(__file__).resolve().parents[1]/'skill/paper-sense'
sys.path.insert(0,str(root/'scripts'))
from stages import run
from trace import trace

class Stages(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.p=Path(tmp.name)
        for source,dest in [('input','research'),('composition','copy')]:
            (self.p/(dest+'.json')).write_text((root/'references'/(source+'.md')).read_text().split('```json')[1].split('```')[0])
        self.step('assess')
    def step(self,m,patch=None):
        with contextlib.redirect_stdout(io.StringIO()) as o:
            run(m,self.p,patch)
        self.assertIn('PAPER_SENSE_STAGE '+m+' OK',o.getvalue())
    def test_end(self):
        self.step('review')
        self.step('publish')
        self.assertTrue(trace(self.p/'final','headline')['locations'])
        with self.assertRaises(ValueError):self.step('publish')
    def test_freeze(self):
        self.step('review')
        p=self.p/'research.json'
        p.write_text(p.read_text().replace('prior finding','changed finding'))
        with self.assertRaisesRegex(ValueError,'Reassess'):self.step('publish')
    def test_edit(self):
        self.step('review')
        p=self.p/'edit.json'
        p.write_text('{"headline":"A limited observation{C1}"}')
        self.step('publish',p)
        self.assertIn('limited',trace(self.p/'final','headline')['locations'][0]['quote'])
    def test_boundary(self):
        self.step('review')
        p=self.p/'edit.json'
        p.write_text('{"claims":{"C1":"replace"}}')
        with self.assertRaisesRegex(ValueError,'Copy may only'):self.step('publish',p)
    def test_mandatory_review(self):
        with self.assertRaisesRegex(ValueError,'Review the base'):self.step('publish')
