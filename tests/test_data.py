import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from validate_data import validate
class DataTests(unittest.TestCase):
 def test_identifiers_and_domains(self):self.assertEqual(validate(),{'rows':916,'valid':True})
