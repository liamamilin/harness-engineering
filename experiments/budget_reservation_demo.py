"""Compare post-charge admission and atomic reservation in a toy budget ledger."""
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier, Lock
import unittest


class Ledger:
    def __init__(self, limit):
        self.limit = limit
        self.committed = 0
        self.pending = {}
        self.lock = Lock()

    def reserve(self, key, cap):
        with self.lock:
            if key in self.pending:
                return False
            if self.committed + sum(self.pending.values()) + cap > self.limit:
                return False
            self.pending[key] = cap
            return True

    def settle(self, key, actual):
        with self.lock:
            if actual is None:
                # Receipt lost: retain exposure until independently reconciled.
                return "unknown"
            cap = self.pending.pop(key)
            self.committed += actual
            return "bound_exceeded" if actual > cap else "settled"

    def release_unstarted(self, key):
        # Only the caller with independent proof of non-start may invoke this.
        return self.settle(key, 0)


def race(reservation, workers=4, cap=4, limit=10):
    ledger = Ledger(limit)
    admitted = Barrier(workers)
    def task(i):
        if reservation:
            allowed = ledger.reserve(i, cap)
        else:
            # Every worker reads the same pre-charge state before the barrier.
            allowed = ledger.committed + cap <= limit
        admitted.wait(timeout=5)
        if allowed:
            if reservation:
                ledger.settle(i, cap)
            else:
                with ledger.lock:
                    ledger.committed += cap
        return allowed
    with ThreadPoolExecutor(max_workers=workers) as pool:
        count = sum(pool.map(task, range(workers)))
    return count, ledger.committed


class TestBudget(unittest.TestCase):
    def test_post_charge_race(self):
        self.assertEqual(race(False), (4, 16))

    def test_atomic_reservation(self):
        self.assertEqual(race(True), (2, 8))

    def test_unknown_exposure_is_held(self):
        ledger = Ledger(10)
        self.assertTrue(ledger.reserve("a", 7))
        self.assertEqual(ledger.settle("a", None), "unknown")
        self.assertFalse(ledger.reserve("b", 4))
        self.assertEqual(ledger.settle("a", 3), "settled")
        self.assertTrue(ledger.reserve("b", 4))

    def test_proven_non_start_releases(self):
        ledger = Ledger(10)
        self.assertTrue(ledger.reserve("a", 10))
        ledger.release_unstarted("a")
        self.assertTrue(ledger.reserve("b", 10))

    def test_bound_is_assumption(self):
        ledger = Ledger(10)
        self.assertTrue(ledger.reserve("a", 5))
        self.assertTrue(ledger.reserve("b", 5))
        self.assertEqual(ledger.settle("a", 7), "bound_exceeded")
        self.assertEqual(ledger.settle("b", 5), "settled")
        self.assertEqual(ledger.committed, 12)


if __name__ == "__main__":
    print("post-charge: admitted, charged =", race(False), flush=True)
    print("reserved:    admitted, charged =", race(True), flush=True)
    unittest.main(verbosity=2)
