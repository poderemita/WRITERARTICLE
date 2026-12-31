import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
from package_delivery import export
from validate_delivery import validate
from validate_evidence import validate as evidence

class Release(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.d = Path(tmp.name)/"project"
        self.d.mkdir()
        self.out = self.d.parent/"out.zip"

    def test_resume_preserves_all_files(self):
        cmd = [sys.executable, str(ROOT/'scripts/new_project.py'), str(self.d)]
        subprocess.run(cmd, check=True, capture_output=True)
        (self.d/'SOURCES.md').write_text('Original research')
        def snapshot():
            return {p:p.read_bytes() for p in self.d.rglob('*') if p.is_file()}
        before = snapshot()
        self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
        self.assertEqual(snapshot(), before)

    def test_only_selected_article(self):
        for name in ['01-a','02-b']:
            (self.d/name).mkdir()
            (self.d/name/'story.md').write_text('Story')
        (self.d/'SOURCES.md').write_text('Private')
        export(self.d,self.out,['md'],['01-a'])
        with zipfile.ZipFile(self.out) as z:
            self.assertEqual(z.namelist(),['project/01-a/story.md'])

    def test_support_only(self):
        (self.d/'SOURCES.md').write_text('research')
        self.assertTrue(validate(self.d,['md']))

    def test_ambiguous_and_full(self):
        for name in ['story.md','private.md','SOURCES.md','story.pdf']:
            (self.d/name).write_text('sample')
        self.assertTrue(validate(self.d,['md']))
        self.assertTrue(validate(self.d,['pdf'],full=True))
        data = dict(canonical_source='story.md',delivery_files=['story.md','SOURCES.md','story.pdf'])
        (self.d/'DELIVERY.json').write_text(json.dumps(data))
        for full in [False, True]:
            export(self.d,self.out,['md'],full=full)
            with zipfile.ZipFile(self.out) as z:
                self.assertEqual(sorted(Path(x).name for x in z.namelist()),sorted(data['delivery_files'] if full else ['story.md']))
        data['delivery_files'].append('../out.zip')
        (self.d/'DELIVERY.json').write_text(json.dumps(data))
        self.assertTrue(validate(self.d,['md'],full=True))

    def test_empty_text(self):
        (self.d/'story.md').write_text('   ')
        self.assertTrue(validate(self.d,['md']))

    def test_missing_loop(self):
        (self.d/'story.md').write_text('body')
        (self.d/'.loop').mkdir()
        self.assertTrue(validate(self.d,['md']))

    def test_evidence(self):
        data=json.loads((ROOT/'evals/fixtures/evidence.json').read_text())
        self.assertFalse(evidence(data, True))
        claim=data['claims'][0]
        for status in ['CONFLICTING','OUTDATED','PARTIALLY_VERIFIED','UNVERIFIED','NOT_AVAILABLE','UNSUPPORTED']:
            claim['evidence_status']=status
            self.assertFalse(evidence(data))
            self.assertTrue(evidence(data,True))
        claim['evidence_status']='VERIFIED'
        claim['review_required']=True
        self.assertTrue(evidence(data,True))
        claim['source_ids']=['missing']
        self.assertTrue(evidence(data))
        self.assertTrue(evidence({'claims':[claim]}))

    def test_routes(self):
        for paths in json.loads((ROOT/'config/task-routing.json').read_text()).values():
            for path in paths:
                self.assertTrue((ROOT/path).is_file(),path)
        self.assertEqual(json.loads((ROOT/'config/context-routing.json').read_text())['always_active'],['SKILL.md'])

    def test_eval_coverage(self):
        prompts=json.loads((ROOT/'evals/cases/prompts.json').read_text(encoding='utf-8'))
        criteria=json.loads((ROOT/'evals/expected-behaviors/criteria.json').read_text())
        self.assertEqual(len(prompts),60)
        self.assertEqual(len({p['category'] for p in prompts}),10)
        self.assertEqual({str(p['id']) for p in prompts},set(criteria))


    def test_evidence_blocks_delivery(self):
        (self.d/'article.md').write_text('Story')
        data=json.loads((ROOT/'evals/fixtures/evidence.json').read_text())
        ledger=self.d/'EVIDENCE.json'
        ledger.write_text(json.dumps(data))
        self.assertFalse(validate(self.d,['md']))
        data['claims'][0]['evidence_status']='OUTDATED'
        ledger.write_text(json.dumps(data))
        with self.assertRaises(ValueError):
            export(self.d,self.out,['md'])
        self.assertFalse(self.out.exists())

    def test_series_images(self):
        (self.d/'IMAGES').mkdir()
        (self.d/'IMAGES/photo.png').write_bytes(b'sample')
        (self.d/'IMAGES/notes.txt').write_text('Private')
        export(self.d,self.out,['images'])
        with zipfile.ZipFile(self.out) as z:
            self.assertEqual(z.namelist(),['project/IMAGES/photo.png'])

    def test_context_and_comparison(self):
        from context_report import report
        from compare_evals import compare
        self.assertLess(report()['edit']['words'],report()['article']['words'])
        paths=[]
        for model in ['A','B']:
            path=self.d/(model+'.json')
            record=dict(model=model,version='fixture',run=1,answers={str(i):'example' for i in range(1,61)},grades={str(i):'pass' for i in range(1,61)})
            if model=='B':
                record['grades']['1']='fail'
            path.write_text(json.dumps(record))
            paths.append(path)
        result=compare(paths)
        self.assertEqual(len(result),2)
        self.assertEqual(result[1]['failures'],[[1,'1']])
        with self.assertRaises(ValueError):
            compare(paths+paths)
