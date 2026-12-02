import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from analyze import analyze
class AnalysisTests(unittest.TestCase):
 def test_population_balance(self):
  s=analyze();self.assertEqual(s['characters'],s['deaths']+s['no_death_record']);self.assertEqual(s['deaths'],306)
 def test_missing_year_excluded_from_mean(self):
  s=analyze();self.assertEqual(s['missing_death_year'],2);self.assertAlmostEqual(s['mean_death_year'],299.1578947368421)
