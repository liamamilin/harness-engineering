import unittest
from dataclasses import replace
from derive import Task, derive

BASE = Task("summarize text", "valid schema", "none", "single", "deterministic",
            False, False, False, False, False, False, False, False, False, False, False)

def ids(t):
    return {x["pattern"] for x in derive(t)["decisions"]}

class DerivationTests(unittest.TestCase):
    def test_minimal(self):
        self.assertEqual(ids(BASE), {"PAT01", "PAT02", "PAT13"})
    def test_read_needs_authority(self):
        self.assertTrue({"PAT04", "PAT05"} <= ids(replace(BASE, world="read")))
    def test_write_needs_receipt_or_block(self):
        t = replace(BASE, world="write", uncertain_effect=True)
        self.assertEqual(derive(t)["status"], "needs_resolution")
        self.assertTrue({"PAT06", "PAT10", "PAT11"} <= ids(replace(t, receipt_available=True)))
    def test_fixed_not_adaptive(self):
        self.assertIn("PAT08", ids(replace(BASE, control="fixed")))
        self.assertNotIn("PAT07", ids(replace(BASE, control="fixed")))
    def test_adaptive(self):
        self.assertIn("PAT07", ids(replace(BASE, control="adaptive")))
    def test_compaction(self):
        self.assertIn("PAT09", ids(replace(BASE, context_overflow=True)))
    def test_resume(self):
        self.assertIn("PAT10", ids(replace(BASE, resume_required=True)))
    def test_unsafe_parallel_serialized(self):
        self.assertNotIn("PAT12", ids(replace(BASE, parallel_requested=True, independent_work=True)))
    def test_safe_candidate_parallel(self):
        self.assertIn("PAT12", ids(replace(BASE, parallel_requested=True, independent_work=True, merge_defined=True)))
    def test_budget_without_bound(self):
        self.assertEqual(derive(replace(BASE, hard_budget=True))["status"], "needs_resolution")
    def test_human_gate(self):
        self.assertIn("PAT03", ids(replace(BASE, acceptance_kind="human")))
    def test_untrusted_data(self):
        self.assertIn("PAT14", ids(replace(BASE, untrusted_input=True)))
    def test_recurrence(self):
        self.assertIn("PAT15", ids(replace(BASE, recurring=True)))
    def test_unknown_rejected(self):
        with self.assertRaises(ValueError):
            replace(BASE, context_overflow=None)
    def test_inconsistent_rejected(self):
        with self.assertRaises(ValueError):
            replace(BASE, uncertain_effect=True)
    def test_no_goal(self):
        with self.assertRaises(ValueError):
            replace(BASE, goal="")

if __name__ == "__main__":
    unittest.main()
