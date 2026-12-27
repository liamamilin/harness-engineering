"""SQLite-backed simulation of an atomic service-side idempotency contract."""
import hashlib
import multiprocessing as mp
import os
from pathlib import Path
import sqlite3
import tempfile
import unittest


def initialize(path):
    with sqlite3.connect(path) as db:
        db.executescript("""
        CREATE TABLE keys(scope TEXT, key TEXT, digest TEXT, expires INTEGER,
          effect_id INTEGER, PRIMARY KEY(scope, key));
        CREATE TABLE effects(id INTEGER PRIMARY KEY, scope TEXT, payload TEXT);
        """)


def apply(path, scope, key, payload, now=0, ttl=30, crash=False):
    digest = hashlib.sha256(payload.encode()).hexdigest()
    with sqlite3.connect(path, timeout=15) as db:
        db.execute("BEGIN IMMEDIATE")
        row = db.execute(
            "SELECT digest,expires,effect_id FROM keys WHERE scope=? AND key=?",
            (scope, key),
        ).fetchone()
        if row and row[1] > now:
            if row[0] != digest:
                return "conflict", None
            return "replayed", row[2]
        if row:
            db.execute("DELETE FROM keys WHERE scope=? AND key=?", (scope, key))
        effect_id = db.execute(
            "INSERT INTO effects(scope,payload) VALUES(?,?)", (scope, payload)
        ).lastrowid
        db.execute("INSERT INTO keys VALUES(?,?,?,?,?)",
                   (scope, key, digest, now + ttl, effect_id))
    # Commit completed. A caller may still receive no receipt.
    if crash:
        os._exit(17)
    return "applied", effect_id


def count(path):
    with sqlite3.connect(path) as db:
        return db.execute("SELECT COUNT(*) FROM effects").fetchone()[0]


def worker(args):
    return apply(*args)


class TestContract(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = str(Path(self.tmp.name) / "service.sqlite")
        initialize(self.path)

    def test_concurrent_processes(self):
        args = (self.path, "tenant-a", "k", "write")
        with mp.get_context("spawn").Pool(4) as pool:
            results = pool.map(worker, [args] * 12)
        self.assertEqual(sum(r[0] == "applied" for r in results), 1)
        self.assertEqual(sum(r[0] == "replayed" for r in results), 11)
        self.assertEqual(len({r[1] for r in results}), 1)
        self.assertEqual(count(self.path), 1)
        print("concurrent: 12 calls, 1 applied, 11 replayed, 1 effect", flush=True)

    def test_same_key_changed_payload(self):
        apply(self.path, "tenant-a", "k", "write")
        self.assertEqual(apply(self.path, "tenant-a", "k", "other"),
                         ("conflict", None))
        self.assertEqual(count(self.path), 1)

    def test_scope_separation(self):
        a = apply(self.path, "tenant-a", "k", "write")
        b = apply(self.path, "tenant-b", "k", "write")
        self.assertNotEqual(a[1], b[1])
        self.assertEqual(count(self.path), 2)

    def test_retention_expiry(self):
        apply(self.path, "tenant-a", "k", "write", now=0)
        self.assertEqual(apply(self.path, "tenant-a", "k", "write", now=29)[0],
                         "replayed")
        self.assertEqual(apply(self.path, "tenant-a", "k", "write", now=30)[0],
                         "applied")
        self.assertEqual(count(self.path), 2)
        print("expiry: 2 effects, guarantee ends at TTL", flush=True)

    def test_process_death_after_commit(self):
        proc = mp.get_context("spawn").Process(
            target=apply, args=(self.path, "tenant-a", "k", "write"),
            kwargs={"crash": True})
        proc.start()
        proc.join(15)
        if proc.is_alive():
            proc.kill()
            proc.join()
            self.fail("worker timeout")
        self.assertEqual(proc.exitcode, 17)
        self.assertEqual(apply(self.path, "tenant-a", "k", "write")[0],
                         "replayed")
        self.assertEqual(count(self.path), 1)
        print("crash: exit 17 after commit; new connection replayed; 1 effect",
              flush=True)


if __name__ == "__main__":
    unittest.main(verbosity=2)
