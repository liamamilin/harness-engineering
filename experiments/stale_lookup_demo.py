"""Deterministic counterexample: a negative read need not prove non-execution."""
import unittest


class Service:
    def __init__(self, hide_reads=0, deduplicate=False):
        self.hide_reads = hide_reads
        self.deduplicate = deduplicate
        self.records = []
        self.calls = self.reads = 0

    def execute(self, key, fault=None):
        self.calls += 1
        if fault == "before":
            raise TimeoutError("no receipt")
        if not self.deduplicate or key not in self.records:
            self.records.append(key)
        if fault == "after":
            raise TimeoutError("no receipt")

    def lookup(self, key):
        self.reads += 1
        return self.reads > self.hide_reads and key in self.records


def run(policy, fault, hidden):
    s = Service(hidden, deduplicate=policy == "idempotent")
    key = "operation-1"
    try:
        s.execute(key, fault)
    except TimeoutError:
        if policy == "one_read":
            if not s.lookup(key):
                s.execute(key)
        elif policy == "bounded_poll":
            if not any(s.lookup(key) for _ in range(3)):
                return len(s.records), s.calls, s.reads, "unknown"
        elif policy == "idempotent":
            s.execute(key)
        else:
            raise ValueError(policy)
    return len(s.records), s.calls, s.reads, "done"


class TestStaleLookup(unittest.TestCase):
    def test_false_negative_duplicates(self):
        self.assertEqual(run("one_read", "after", 1), (2, 2, 1, "done"))

    def test_poll_can_observe_later(self):
        self.assertEqual(run("bounded_poll", "after", 2), (1, 1, 3, "done"))

    def test_poll_exhaustion_stays_unknown(self):
        self.assertEqual(run("bounded_poll", "after", 3), (1, 1, 3, "unknown"))

    def test_same_observation_different_world(self):
        a = run("bounded_poll", "after", 3)
        b = run("bounded_poll", "before", 3)
        self.assertEqual(a[1:], b[1:])
        self.assertNotEqual(a[0], b[0])

    def test_idempotent_recovery_both_faults(self):
        for fault in ("before", "after"):
            self.assertEqual(run("idempotent", fault, 99), (1, 2, 0, "done"))

    def test_no_fault(self):
        for policy in ("one_read", "bounded_poll", "idempotent"):
            self.assertEqual(run(policy, None, 99), (1, 1, 0, "done"))


if __name__ == "__main__":
    for fault, hidden in (("after", 0), ("after", 2), ("after", 3), ("before", 3)):
        for policy in ("one_read", "bounded_poll", "idempotent"):
            print(fault, hidden, policy, run(policy, fault, hidden))
    unittest.main()
