import multiprocessing as mp
import tempfile
import unittest
from dataclasses import replace

from minimal_harness import Contract, FINISH, Harness, WRITE, crash_worker, scripted


class HarnessTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def open(self, contract=Contract()):
        h = Harness(self.tmp.name, contract)
        self.addCleanup(h.close)
        return h

    def crash(self, phase):
        p = mp.get_context("spawn").Process(target=crash_worker, args=(self.tmp.name, phase))
        p.start()
        p.join(15)
        if p.is_alive():
            p.kill()
            p.join()
            self.fail("worker timed out")
        self.assertEqual(p.exitcode, 17)

    def test_normal(self):
        h = self.open()
        self.assertEqual(h.run(scripted([{"kind": "read", "key": "result"}, WRITE, FINISH])), "accepted")
        self.assertEqual(h.world.read("result"), "done")
        self.assertEqual(h.count("operations"), 1)

    def test_false_finish(self):
        h = self.open()
        self.assertEqual(h.run(scripted([FINISH, WRITE, FINISH])), "accepted")
        self.assertEqual(h.steps()[0][2], "rejected by verifier")

    def test_unauthorized_and_malformed(self):
        h = self.open()
        self.assertEqual(h.run(scripted([{"kind": "write", "key": "private", "value": "x"},
                                         {"kind": ["write"]}, FINISH])), "exhausted")
        self.assertIsNone(h.world.read("private"))
        self.assertEqual(h.count("operations"), 0)
        self.assertEqual(h.steps()[0][2], "invalid or unauthorized")

    def test_step_budget_persists(self):
        c = replace(Contract(), max_steps=2)
        h = self.open(c)
        self.assertEqual(h.run(scripted([FINISH])), "exhausted")
        h2 = self.open(c)
        self.assertEqual(h2.run(scripted([WRITE])), "exhausted")
        self.assertEqual(h2.count("steps"), 2)

    def test_write_budget(self):
        h = self.open(replace(Contract(), max_writes=1))
        wrong = dict(WRITE, value="wrong")
        self.assertEqual(h.run(scripted([wrong, WRITE, FINISH])), "exhausted")
        self.assertEqual(h.world.read("result"), "wrong")
        self.assertEqual(h.count("operations"), 1)
        self.assertEqual(h.steps()[1][2], "write budget denied")

    def test_real_postcommit_crash(self):
        self.crash("after_world")
        h = self.open()
        self.assertEqual(h.world.read("result"), "done")
        self.assertEqual(h.steps()[0][2], "pending")
        self.assertEqual(h.run(scripted([WRITE, FINISH])), "accepted")
        self.assertEqual(h.steps()[0][2], "reconciled receipt")
        self.assertEqual(h.world.db.execute("SELECT count(*) FROM effects").fetchone()[0], 1)

    def test_real_precommit_crash_blocks(self):
        self.crash("before_world")
        h = self.open()
        self.assertEqual(h.run(scripted([WRITE, FINISH])), "blocked")
        self.assertEqual(h.run(scripted([WRITE, FINISH])), "blocked")
        self.assertEqual(h.count("steps"), 1)
        self.assertIsNone(h.world.read("result"))

    def test_contract_change(self):
        self.open()
        with self.assertRaises(ValueError):
            Harness(self.tmp.name, replace(Contract(), value="new"))

    def test_payload_conflict(self):
        h = self.open()
        receipt = h.world.write("one", "result", "done")
        self.assertEqual(h.world.write("one", "result", "done"), receipt)
        with self.assertRaises(ValueError):
            h.world.write("one", "result", "other")
        self.assertEqual(h.world.read("result"), "done")


if __name__ == "__main__":
    unittest.main()
