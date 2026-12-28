import unittest
from paired_runner import benchmark, dry_model, fixtures, run_one, summarize, verify
class PairedTests(unittest.TestCase):
    def test_fixtures(self):
        data=fixtures()
        self.assertEqual(len(data),10)
        self.assertEqual(len({t.id for t in data}),10)
    def test_verifier(self):
        t=fixtures()[0]
        self.assertFalse(verify('{"id":"alpha","approved_units":true}',t)[0])
        self.assertFalse(verify('not json',t)[0])
        self.assertTrue(verify('{"id":"alpha","approved_units":3}',t)[0])
    def test_dry(self):
        s=summarize(benchmark(dry_model,"fake",fixtures()))
        self.assertEqual(s["single"]["false_accept"],10)
        self.assertEqual(s["blind_retry"]["false_accept"],10)
        self.assertEqual(s["verified"]["objective_pass"],10)
        self.assertEqual(s["verified"]["calls"],20)
    def test_fail_closed(self):
        def bad(*args): raise RuntimeError("secret")
        r=run_one(fixtures()[0],"verified",bad,"fake",0)
        self.assertFalse(r["accepted"]);self.assertEqual(r["calls"],1)
        self.assertEqual(r["error"],"RuntimeError")
    def test_equal_upper_limit(self):
        rows=benchmark(dry_model,"fake",fixtures(),repeats=2)
        self.assertEqual(len(rows),60)
        self.assertLessEqual(sum(r["calls"] for r in rows),100)
        self.assertTrue(all(r["calls"]<=2 for r in rows))
if __name__=="__main__":unittest.main()
