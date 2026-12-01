import unittest,csv,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class ProjectTests(unittest.TestCase):
 def test_required_files(self):
  for name in ['README.md','LICENSE','.gitignore','CONTRIBUTING.md','index.html']:
   self.assertTrue((ROOT/name).is_file(),name)
 def test_dashboard_contains_clean_population(self):
  with (ROOT/'data/processed/characters_clean.csv').open(encoding='utf-8-sig',newline='') as f:rows=list(csv.DictReader(f))
  self.assertEqual(len(rows),916);self.assertEqual(sum(r['is_dead'].lower()=='true' for r in rows),306)
