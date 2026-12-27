"""Deterministic fault injection: recovery after tool effect, before acknowledgement.

No LLM, external API, network, or actual financial effects. Python 3.10+.
Run: python experiments/tool_recovery_demo.py
"""
from collections import Counter
from dataclasses import dataclass, field
import unittest


class LostAck(RuntimeError):
    pass


@dataclass
class FakeService:
    fault: str = "after_commit"
    supports_idempotency: bool = False
    effects: list[str] = field(default_factory=list)
    receipts: dict[str, int] = field(default_factory=dict)
    calls: int = 0

    def apply(self, key: str) -> int:
        self.calls += 1
        if self.supports_idempotency and key in self.receipts:
            return self.receipts[key]
        if self.calls == 1 and self.fault == "before_commit":
            raise LostAck("request lost before effect")
        self.effects.append(key)
        receipt = len(self.effects)
        self.receipts[key] = receipt
        if self.calls == 1 and self.fault == "after_commit":
            raise LostAck("effect happened; acknowledgement lost")
        return receipt

    def lookup(self, key: str) -> int | None:
        return self.receipts.get(key)


def execute(service: FakeService, strategy: str, key: str) -> tuple[str, list[str]]:
    # Persist intent before the first tool call in production; here only simulate in memory.
    trace = ["intent_recorded"]
    try:
        service.apply(key)
        return "done", trace + ["acknowledged"]
    except LostAck:
        trace.append("outcome_unknown")
    if strategy == "blind":
        service.apply(key)
        return "done", trace + ["retried"]
    if strategy == "reconcile":
        if service.lookup(key) is not None:
            return "done", trace + ["found_existing_effect"]
        service.apply(key)
        return "done", trace + ["confirmed_absent_then_retried"]
    if strategy == "idempotent":
        if not service.supports_idempotency:
            raise ValueError("service must enforce idempotency")
        service.apply(key)
        return "done", trace + ["retried_same_key"]
    if strategy == "stop_unknown":
        return "unknown", trace + ["blocked_for_reconciliation"]
    raise ValueError(strategy)


def trial(strategy: str, fault: str) -> dict:
    service = FakeService(fault=fault, supports_idempotency=strategy == "idempotent")
    state, trace = execute(service, strategy, "task-42/tool-1")
    duplicates = sum(max(0, count - 1) for count in Counter(service.effects).values())
    return {"strategy": strategy, "fault": fault, "state": state,
            "effects": len(service.effects), "duplicates": duplicates,
            "apply_calls": service.calls, "trace": trace}


class RecoveryTests(unittest.TestCase):
    def test_blind_retry_duplicates_after_commit(self):
        self.assertEqual(trial("blind", "after_commit")["duplicates"], 1)

    def test_reconcile_avoids_duplicate(self):
        result = trial("reconcile", "after_commit")
        self.assertEqual((result["effects"], result["apply_calls"]), (1, 1))

    def test_reconcile_retries_when_absent(self):
        result = trial("reconcile", "before_commit")
        self.assertEqual((result["effects"], result["apply_calls"]), (1, 2))

    def test_idempotent_retry_both_faults(self):
        for fault in ("before_commit", "after_commit"):
            result = trial("idempotent", fault)
            self.assertEqual((result["state"], result["effects"], result["duplicates"]),
                             ("done", 1, 0))

    def test_unknown_is_not_success(self):
        for fault in ("before_commit", "after_commit"):
            self.assertEqual(trial("stop_unknown", fault)["state"], "unknown")

    def test_no_fault_all_strategies(self):
        for strategy in ("blind", "reconcile", "idempotent", "stop_unknown"):
            result = trial(strategy, "none")
            self.assertEqual((result["state"], result["effects"], result["apply_calls"]),
                             ("done", 1, 1))


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(RecoveryTests)
    tested = unittest.TextTestRunner(verbosity=2).run(suite)
    if not tested.wasSuccessful():
        raise SystemExit(1)
    for fault in ("none", "before_commit", "after_commit"):
        for strategy in ("blind", "reconcile", "idempotent", "stop_unknown"):
            print(trial(strategy, fault))
