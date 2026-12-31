import json, subprocess, sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class ReliabilityEnvelope(unittest.TestCase):
    def test_config_contract(self):
        cfg=json.loads((ROOT/'config'/'reliability-envelope.json').read_text(encoding='utf-8'))
        self.assertTrue(cfg['non_compensatory_gates'])
        self.assertFalse(cfg['dimensions']['authority_quality']['raw_source_count_affects_score'])
        self.assertEqual(len(cfg['dimensions']),8)
    def test_dependency_contract(self):
        dep=json.loads((ROOT/'config'/'dependency-contract.json').read_text(encoding='utf-8'))
        for k in ['runtime_generated','external','informational','optional','informational_source_patterns','ignore_edges']:
            self.assertIsInstance(dep[k],list)
    def test_validator(self):
        p=subprocess.run([sys.executable,str(ROOT/'scripts'/'validate_reliability_envelope.py')],capture_output=True,text=True)
        self.assertEqual(p.returncode,0,p.stdout+p.stderr)
        self.assertIn('PASS',p.stdout)
if __name__=='__main__': unittest.main()
