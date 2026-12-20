import json
from pathlib import Path
import unittest
from replacement_graph import audit

ROWS = json.loads(Path(__file__).with_name("fixture.json").read_text())
OUT = audit(ROWS)
def component(id_):
    return next(g for g in OUT["components"] if "SYN-"+id_ in g["observed_certificates"])
def names(comp): return set(comp["flags"])
class GraphTests(unittest.TestCase):
    def test_chain_direction_and_extract_only_terminal(self):
        c = component("A")
        self.assertEqual(c["edges_old_to_new"], [["SYN-A","SYN-B"],["SYN-B","SYN-C"]])
        self.assertEqual(c["observed_chain_terminal"], "SYN-C")
    def test_duplicate_rows_do_not_add_edges(self):
        self.assertEqual(OUT["repeated_certificate_rows"], 4)
        self.assertEqual(OUT["observed_rows"], 22)
        self.assertEqual(OUT["distinct_observed_certificates"], 18)
    def test_fork(self):
        self.assertEqual(names(component("D")), {"multiple_declared_successors"})
        self.assertIsNone(component("D")["observed_chain_terminal"])
    def test_cycle(self):
        self.assertEqual(names(component("G")), {"directed_cycle_in_component"})
    def test_self(self):
        self.assertEqual(names(component("J")), {"self_reference","directed_cycle_in_component"})
    def test_missing_predecessor_is_not_observed_certificate(self):
        c=component("K")
        self.assertEqual(c["absent_predecessors"],["SYN-GHOST"])
        self.assertEqual(c["observed_certificates"],["SYN-K"])
        self.assertIn("referenced_predecessor_not_in_extract", c["flags"])
    def test_conflicting_parents_quarantine_all(self):
        c=component("L")
        self.assertEqual(c["observed_certificates"],["SYN-L","SYN-M","SYN-N"])
        self.assertEqual(names(c),{"conflicting_predecessor_values"})
        self.assertIsNone(c["observed_chain_terminal"])
    def test_blank_vs_nonblank_conflict(self):
        self.assertEqual(names(component("P")),{"blank_and_populated_across_rows"})
    def test_absent_column_vs_blank(self):
        self.assertEqual(names(component("R")),{"predecessor_column_unavailable"})
        self.assertEqual(names(component("S")),set())
    def test_common_building_gives_no_edge(self):
        self.assertNotEqual(component("S"), component("T"))
        self.assertEqual(component("T")["status"],"no_recorded_replacement_edge")
    def test_attestation_annotation_does_not_create_new_certificate(self):
        self.assertEqual(component("S")["observed_certificates"], ["SYN-S"])
        self.assertEqual(component("S")["edges_old_to_new"], [])
    def test_permutation_invariance(self):
        self.assertEqual(OUT,audit(list(reversed(ROWS))))
    def test_no_independent_recertification_class(self):
        self.assertTrue(all(c["status"] in {"observed_replacement_chain","no_recorded_replacement_edge","review"} for c in OUT["components"]))
    def test_empty_and_non_synthetic(self):
        self.assertEqual(audit([])["components"],[])
        with self.assertRaises(ValueError): audit([{"numero_dpe":"NOT-A-FIXTURE"}])
    def test_very_long_chain_iterative(self):
        rows=[{"numero_dpe":"SYN-"+str(i),"dpe_a_remplacer":None if i==0 else "SYN-"+str(i-1)} for i in range(5000)]
        self.assertEqual(audit(rows)["components"][0]["observed_chain_terminal"],"SYN-4999")
if __name__ == "__main__": unittest.main(verbosity=2)
