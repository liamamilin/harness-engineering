"""Single-worker, fake-model harness; no network or arbitrary command execution."""
import hashlib
import json
import os
import sqlite3
from dataclasses import asdict, dataclass
from pathlib import Path


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


@dataclass(frozen=True)
class Contract:
    task_id: str = "demo"
    target: str = "result"
    value: str = "done"
    allowed_keys: tuple = ("result",)
    max_steps: int = 8
    max_writes: int = 2


class World:
    """External-system stand-in: effect and receipt atomically committed together."""
    def __init__(self, path):
        self.db = sqlite3.connect(path)
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS objects(key TEXT PRIMARY KEY, value TEXT);
        CREATE TABLE IF NOT EXISTS effects(id TEXT PRIMARY KEY, args_hash TEXT);
        """)

    def read(self, key):
        row = self.db.execute("SELECT value FROM objects WHERE key=?", (key,)).fetchone()
        return row[0] if row else None

    def lookup(self, op_id):
        row = self.db.execute("SELECT args_hash FROM effects WHERE id=?", (op_id,)).fetchone()
        return row[0] if row else None

    def write(self, op_id, key, value):
        args_hash = digest([key, value])
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            existing = self.lookup(op_id)
            if existing is not None:
                if existing != args_hash:
                    raise ValueError("operation ID payload conflict")
                return existing
            self.db.execute("INSERT INTO effects VALUES (?,?)", (op_id, args_hash))
            self.db.execute("INSERT OR REPLACE INTO objects VALUES (?,?)", (key, value))
        return args_hash

    def close(self):
        self.db.close()


class Harness:
    def __init__(self, root, contract):
        root = Path(root)
        root.mkdir(parents=True, exist_ok=True)
        self.c = contract
        self.db = sqlite3.connect(root / "journal.db")
        self.world = World(root / "world.db")
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS task(contract_hash TEXT, status TEXT);
        CREATE TABLE IF NOT EXISTS steps(n INTEGER PRIMARY KEY, action TEXT, result TEXT);
        CREATE TABLE IF NOT EXISTS operations(id TEXT PRIMARY KEY, step INTEGER,
            args_hash TEXT, status TEXT);
        """)
        row = self.db.execute("SELECT contract_hash FROM task").fetchone()
        h = digest(asdict(contract))
        if row and row[0] != h:
            self.close()
            raise ValueError("contract changed; explicit migration required")
        if not row:
            with self.db:
                self.db.execute("INSERT INTO task VALUES (?, 'active')", (h,))

    def close(self):
        self.db.close()
        self.world.close()

    def status(self):
        return self.db.execute("SELECT status FROM task").fetchone()[0]

    def steps(self):
        return self.db.execute("SELECT n, action, result FROM steps ORDER BY n").fetchall()

    def count(self, table):
        # Internal callers only; no model-provided SQL identifiers.
        if table not in ("steps", "operations"):
            raise ValueError("unknown table")
        return self.db.execute("SELECT count(*) FROM " + table).fetchone()[0]

    def set_status(self, status):
        with self.db:
            self.db.execute("UPDATE task SET status=?", (status,))
        return status

    def settle(self, op_id, n, result, state):
        with self.db:
            self.db.execute("UPDATE operations SET status=? WHERE id=?", (state, op_id))
            self.db.execute("UPDATE steps SET result=? WHERE n=?", (result, n))

    def reconcile(self):
        rows = self.db.execute(
            "SELECT id,step,args_hash FROM operations WHERE status!='complete'"
        ).fetchall()
        for op_id, n, expected in rows:
            observed = self.world.lookup(op_id)
            if observed == expected:
                self.settle(op_id, n, "reconciled receipt", "complete")
            else:
                self.settle(op_id, n, "unknown effect; no automatic retry", "unknown")
                return False
        return True

    def valid(self, action):
        if not isinstance(action, dict):
            return False
        kind = action.get("kind")
        if kind == "finish":
            return set(action) == {"kind"}
        if kind not in ("read", "write"):
            return False
        required = {"kind", "key"} | ({"value"} if kind == "write" else set())
        return (set(action) == required and isinstance(action["key"], str)
                and action["key"] in self.c.allowed_keys
                and (kind == "read" or isinstance(action["value"], str)))

    def run(self, model, crash=None):
        if self.status() in ("accepted", "exhausted"):
            return self.status()
        if not self.reconcile():
            return self.set_status("blocked")
        self.set_status("active")
        while self.count("steps") < self.c.max_steps:
            n = self.count("steps") + 1
            action = model(self.steps())
            valid = self.valid(action)
            kind = action["kind"] if valid else "denied"
            result = "invalid or unauthorized"
            if kind == "read":
                result = json.dumps(self.world.read(action["key"]))
            elif kind == "finish":
                result = ("accepted" if self.world.read(self.c.target) == self.c.value
                          else "rejected by verifier")
            elif kind == "write":
                result = "write budget denied"
                if self.count("operations") < self.c.max_writes:
                    op_id = digest([self.c.task_id, n])
                    expected = digest([action["key"], action["value"]])
                    with self.db:
                        self.db.execute("INSERT INTO steps VALUES (?,?,?)",
                                        (n, json.dumps(action), "pending"))
                        self.db.execute("INSERT INTO operations VALUES (?,?,?,?)",
                                        (op_id, n, expected, "pending"))
                    if crash == "before_world":
                        os._exit(17)
                    receipt = self.world.write(op_id, action["key"], action["value"])
                    if crash == "after_world":
                        os._exit(17)
                    if receipt != expected:
                        return self.set_status("blocked")
                    self.settle(op_id, n, "committed receipt", "complete")
                    continue
            # An acceptance decision and its step record are one journal transaction.
            with self.db:
                self.db.execute("INSERT INTO steps VALUES (?,?,?)",
                                (n, json.dumps(action), result))
                if kind == "finish" and result == "accepted":
                    self.db.execute("UPDATE task SET status='accepted'")
            if self.status() == "accepted":
                return "accepted"
        return self.set_status("exhausted")


def scripted(actions):
    """A deterministic model double; uses durable steps rather than in-memory cursor."""
    return lambda history: actions[min(len(history), len(actions) - 1)]


WRITE = {"kind": "write", "key": "result", "value": "done"}
FINISH = {"kind": "finish"}


def crash_worker(root, phase):
    h = Harness(root, Contract())
    try:
        h.run(scripted([WRITE, FINISH]), crash=phase)
    finally:
        h.close()
