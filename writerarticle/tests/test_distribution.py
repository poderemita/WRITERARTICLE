import importlib.util,json,sys,tempfile,unittest,zipfile,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from validate_distribution import validate
from package_skill import export
class Distribution(unittest.TestCase):
 def copy(self):
  t=tempfile.TemporaryDirectory();self.addCleanup(t.cleanup);root=Path(t.name)/ROOT.name;shutil.copytree(ROOT,root,ignore=shutil.ignore_patterns('__pycache__','*.pyc'));return root
 def test_current_inventory(self):self.assertEqual(validate(ROOT),[])
 def test_changed_file_rejected(self):
  root=self.copy();(root/'SKILL.md').write_text('Changed',encoding='utf-8');self.assertTrue(validate(root))
 def test_failed_export_preserves_existing_destination(self):
  root=self.copy();(root/'SKILL.md').write_text('Changed',encoding='utf-8');out=root.parent/'previous.zip';out.write_bytes(b'previous')
  with self.assertRaises(ValueError):export(out,root)
  self.assertEqual(out.read_bytes(),b'previous')
 def test_export_is_complete_and_does_not_mutate_skill(self):
  root=self.copy();out=root.parent/'export.zip';export(out,root)
  with zipfile.ZipFile(out) as z:
   self.assertIsNone(z.testzip());names=set(z.namelist());self.assertIn(root.name+'/agents/openai.yaml',names);self.assertIn(root.name+'/DISTRIBUTION.json',names)
  self.assertEqual(validate(root),[])
if __name__=='__main__':unittest.main()
