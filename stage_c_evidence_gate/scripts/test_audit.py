import unittest,json,csv,hashlib,zlib,io
from decimal import Decimal
from classification import classify,thresholds,O,treatment
class ClassificationTests(unittest.TestCase):
 def test_three_conditional_examples(self):
  self.assertEqual(classify('15.75','387.553585261114','12.18')['label'],'E')
  self.assertEqual(classify('22','386.486356299116','12.32')['label'],'F')
  self.assertEqual(classify('26.19','387','92',True)['label'],'F')
 def test_interpolation(self):self.assertEqual(thresholds('15.75')['ep_e'],Decimal('414.25'))
 def test_strict_energy_boundary(self):
  self.assertEqual(classify(40,330,0)['label'],'F');self.assertEqual(classify(40,'329.99',0)['label'],'E')
 def test_strict_emissions_boundary(self):
  self.assertEqual(classify(40,0,70)['label'],'F');self.assertEqual(classify(40,0,'69.99')['label'],'E')
 def test_floor_before_fractional_threshold(self):self.assertEqual(classify('15.75','414.99',0)['label'],'E')
 def test_worst_component(self):self.assertEqual(classify(40,100,100)['label'],'G')
 def test_area_endpoints(self):
  self.assertEqual(thresholds(7),thresholds(8));self.assertEqual(classify(40,330,0)['label'],classify('40.01',330,0)['label'])
 def test_high_table(self):
  self.assertEqual(thresholds('26.19',True)['ep_e'],Decimal('419.43'));self.assertEqual(classify(40,450,0,True)['label'],'F');self.assertEqual(classify(40,450,0,False)['label'],'G')
 def test_rounding_area_is_not_invariant(self):
  self.assertEqual(classify('15.75',414,0)['label'],'E');self.assertEqual(classify('15.8',414,0)['label'],'F')
 def test_invalid(self):
  for args in [(0,100,1),(-1,100,1),(20,-1,1),(20,100,'NaN')]:
   with self.assertRaises(ValueError):classify(*args)
 def test_mechanisms(self):self.assertNotEqual(treatment('G','F'),treatment('F','E'))
 def test_monotonic_thresholds(self):
  for area in range(8,41):
   for high in [False,True]:
    t=thresholds(area,high)
    for p in ['ep','ges']:self.assertEqual(sorted(t[p+'_'+c] for c in 'abcdef'),[t[p+'_'+c] for c in 'abcdef'])
class EvidenceTests(unittest.TestCase):
 def test_historical_hashes(self):
  h={'dpe_logement.deflate':'9f4cfffb15b40ce3eed62552cb60793d53423d407fc955d45e6aa0500865267d','dpe_logement.csv':'d1a0312c1474623f6423f67d0de150cac1019974bf346dc8fa2979c20c97d8b2','relations.csv':'ed91669368fca27ad9a7b60114418fc19d5f42af1f82760b1931d3cd48041817'}
  for n,v in h.items():self.assertEqual(hashlib.sha256((O/'raw'/n).read_bytes()).hexdigest(),v)
 def test_deflate_roundtrip(self):self.assertEqual(zlib.decompress((O/'raw/dpe_logement.deflate').read_bytes(),-15),(O/'raw/dpe_logement.csv').read_bytes())
 def test_cohort_target(self):
  x=json.loads((O/'derived/cohort_summary.json').read_text(encoding='utf-8'));self.assertEqual((x['records'],x['small_apartments'],x['distinct_associations']),(3429,318,400));self.assertEqual(x['group_degree_distribution'],{'1':246,'2':63,'3':8,'4':1})
 def test_no_silent_treatment_or_outcome(self):
  rows=list(csv.DictReader(io.StringIO((O/'DPE_TREATMENT_AUDIT.csv').read_text(encoding='utf-8-sig'))));self.assertEqual(len(rows),318)
  for r in rows:self.assertEqual(r['verified_2024_label'],'UNRESOLVED');self.assertEqual(r['rental_use'],'UNOBSERVED')
 def test_protected_reports(self):
  base=json.loads((O/'logs/protected_baseline.json').read_text(encoding='utf-8'))
  for n,h in base.items():self.assertEqual(hashlib.sha256((O.parent/n).read_bytes()).hexdigest(),h)
if __name__=='__main__':unittest.main(verbosity=2)
