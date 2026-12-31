import json,sys,tempfile,unittest,zipfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from validate_delivery import validate
from validate_article import check, SCHEMA
from check_article import check as check_md
from package_delivery import export
class EditorialModes(unittest.TestCase):
 def setUp(self):
  self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup);self.root=Path(self.temp.name)/'article';self.root.mkdir()
 def test_markdown_without_images_or_scaffold(self):
  (self.root/'article.md').write_text('# Title\n\nText',encoding='utf-8');self.assertEqual(validate(self.root,['md']),[])
 def test_requested_pdf_missing_single_article(self):
  self.assertTrue(validate(self.root,['pdf']))
 def test_no_implicit_format(self):self.assertTrue(validate(self.root))
 def test_series_all_articles_checked(self):
  for name in ['01-first','02-second']:(self.root/name).mkdir()
  (self.root/'01-first/a.md').write_text('article');self.assertTrue(validate(self.root,['md']))
 def test_custom_series_and_escape(self):
  (self.root/'draft').mkdir();(self.root/'draft/a.md').write_text('text')
  self.assertEqual(validate(self.root,['md'],['draft']),[]);self.assertTrue(validate(self.root,['md'],['..']))
 def test_zero_length_output_rejected(self):
  (self.root/'a.pdf').touch();self.assertTrue(validate(self.root,['pdf']))
 def test_existing_broken_advanced_state_not_bypassed(self):
  (self.root/'a.md').write_text('text');(self.root/'.loop').mkdir();(self.root/'.loop/state.json').write_text('{')
  self.assertTrue(validate(self.root,['md']))
 def test_schema_nested_types_and_constant(self):
  schema=json.loads(SCHEMA.read_text()); valid={'schema_version':1,'project_id':'p','thesis':'t','intent':'i','architecture':['a'],'evidence':[],'voice':'','visual_thesis':'','locked_facts':[],'delivery_lineage':{}}
  self.assertEqual(check(valid,schema),[])
  for field,value in [('schema_version',True),('evidence',['unsupported']),('architecture',[12]),('delivery_lineage',[]),('project_id','')]:
   with self.subTest(field=field):self.assertTrue(check(dict(valid,**{field:value}),schema))
 def test_schema_unsupported_keyword_fails(self):self.assertTrue(check('a',{'pattern':'x'}))
 def test_markdown_local_errors_and_code_fences(self):
  p=self.root/'a.md';p.write_text('# Title\n```md\n![Fake](missing.png)\n```\n![Real](real.png)\n',encoding='utf-8')
  e,_,_=check_md(p);self.assertEqual(len(e),1)
 def test_markdown_remote_not_claimed_checked(self):
  p=self.root/'a.md';p.write_text('# Title\n[Source](https://example.com)')
  e,w,u=check_md(p);self.assertFalse(e);self.assertEqual(u,['https://example.com'])
 def test_revision_preserves_source(self):
  p=self.root/'a.md';p.write_text('# Existing\n\nRevised prose.');before=p.read_bytes();check_md(p);validate(self.root,['md']);self.assertEqual(p.read_bytes(),before);self.assertFalse((self.root/'ARTICLE.json').exists())
 def test_archive_preserves_previous_on_validation_failure(self):
  out=self.root.parent/'delivery.zip';out.write_bytes(b'previous')
  with self.assertRaises(ValueError):export(self.root,out,['pdf'])
  self.assertEqual(out.read_bytes(),b'previous')
 def test_archive_markdown_and_inside_root_rejected(self):
  (self.root/'a.md').write_text('# Article');out=self.root.parent/'delivery.zip';export(self.root,out,['md'])
  with zipfile.ZipFile(out) as z:self.assertIn('article/a.md',z.namelist())
  with self.assertRaises(ValueError):export(self.root,self.root/'delivery.zip',['md'])
if __name__=='__main__':unittest.main()
