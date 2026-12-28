"""Transparent candidate architecture generator. Advisory, not a runtime or permission grant."""
from dataclasses import dataclass, fields
from typing import Literal
import argparse
import json
from pathlib import Path

@dataclass(frozen=True)
class Task:
    goal: str
    acceptance: str
    world: Literal["none", "read", "write"]
    control: Literal["single", "fixed", "adaptive"]
    acceptance_kind: Literal["deterministic", "human", "hybrid"]
    context_overflow: bool
    resume_required: bool
    uncertain_effect: bool
    receipt_available: bool
    parallel_requested: bool
    independent_work: bool
    merge_defined: bool
    hard_budget: bool
    trusted_cost_bound: bool
    recurring: bool
    untrusted_input: bool

    def __post_init__(self):
        for name in ("goal", "acceptance"):
            if not isinstance(getattr(self, name), str) or not getattr(self, name).strip():
                raise ValueError(f"{name}: explicit nonempty text required")
        for name, allowed in {
            "world": ("none", "read", "write"),
            "control": ("single", "fixed", "adaptive"),
            "acceptance_kind": ("deterministic", "human", "hybrid"),
        }.items():
            if getattr(self, name) not in allowed:
                raise ValueError(f"{name}: choose from {allowed}")
        for field in fields(self):
            if field.name not in ("goal", "acceptance", "world", "control", "acceptance_kind"):
                if type(getattr(self, field.name)) is not bool:
                    raise ValueError(f"{field.name}: explicit boolean required")
        if self.uncertain_effect and self.world != "write":
            raise ValueError("uncertain_effect requires world=write")
        if self.receipt_available and not self.uncertain_effect:
            raise ValueError("receipt_available is only relevant for uncertain_effect")

def derive(t: Task) -> dict:
    decisions, blockers, omitted = [], [], []
    def add(id, why, contract, mechanism, check):
        decisions.append(dict(pattern=id, reason=why, contract=contract,
                              mechanism=mechanism, acceptance_test=check))
    add("PAT01", "All tasks need explicit delivery", "TaskContract / DeliveryContract",
        "Versioned goal and independent acceptance", "Wrong output cannot be marked accepted")
    add("PAT02", "A model is a fallible dependency", "ModelContract",
        "Capability profile and typed response", "Malformed proposal rejected")
    if t.acceptance_kind != "deterministic":
        add("PAT03", "Quality is not fully machine-decidable", "DeliveryContract",
            "Human sign-off at delivery; record partial results", "No sign-off, no final acceptance")
    if t.world != "none":
        add("PAT04", "Need external observations", "ObservationContract",
            "Source/version/time-aware reader", "Stale observation rejected or labeled")
        add("PAT05", "External access needs a bounded authority", "AuthorityContract / OperationContract",
            "Typed tool and resource scope; independent enforcement", "Out-of-scope read/write denied")
    else:
        omitted.append("External tools: no external world access required")
    if t.world == "write":
        add("PAT06", "Writing changes real state", "OperationContract",
            "Record proposed operations and verify affected resource", "Wrong resource or payload cannot commit")
    if t.control == "adaptive":
        add("PAT07", "Next action depends on results", "Run/CheckpointContract",
            "Bounded propose/execute/observe loop with stop rules", "No-progress loop terminates")
    elif t.control == "fixed":
        add("PAT08", "Known dependency order", "Run/CheckpointContract",
            "Explicit workflow; model only at uncertain nodes", "Cannot skip prerequisite")
    else:
        omitted.append("Autonomous loop: single call is sufficient by stated assumption")
    if t.context_overflow:
        add("PAT09", "Required information exceeds model view", "ObservationContract / ModelContract",
            "Pinned constraints + selective retrieval / compression", "Early constraint survives projection")
    else:
        omitted.append("Context compaction: not a stated bottleneck")
    if t.resume_required or t.uncertain_effect:
        add("PAT10", "Run state must survive interruption or uncertain effects", "Run/CheckpointContract",
            "Durable task/version/operation journal", "Restart reads committed and pending state")
    else:
        omitted.append("Durable checkpoint: rerun acceptable by stated assumption")
    if t.uncertain_effect:
        if t.receipt_available:
            add("PAT11", "Response loss may hide successful action", "OperationContract",
                "Stable operation ID, payload binding and receipt reconciliation", "Lost response is not blindly replayed")
        else:
            blockers.append("Unknown external effect without reliable receipt: require manual reconciliation; no autonomous replay")
    if t.parallel_requested:
        if t.independent_work and t.merge_defined:
            add("PAT12", "Work is separable and merge criterion exists", "TaskContract / ResourceContract",
                "Isolated work units, scoped budgets, integration gate", "Concurrent conflict fails merge gate")
        else:
            omitted.append("Parallelism refused: independence or merge criterion absent; use serial control")
    else:
        omitted.append("Multi-agent coordination: no parallel requirement")
    add("PAT13", "Every execution has finite resources", "ResourceContract",
        "Finite steps/time; reservation when a trusted bound exists", "Exhausted budget stops admission")
    if t.hard_budget and not t.trusted_cost_bound:
        blockers.append("Hard cost cap cannot be promised without a trusted upper bound; block paid admission or renegotiate cap")
    if t.untrusted_input:
        add("PAT14", "Input may contain misleading instructions", "ObservationContract / AuthorityContract",
            "Separate data from authority; validate actions outside model", "External text cannot grant permission")
    if t.recurring:
        add("PAT15", "Repeated task creates evidence for improvement", "DeliveryContract",
            "Versioned traces, regression set, reviewed promotion and rollback", "Regression blocks promotion")
    else:
        omitted.append("Evolution platform: retain basic evidence without automatic promotion")
    return {"goal": t.goal, "acceptance": t.acceptance,
            "status": "needs_resolution" if blockers else "candidate_not_validated",
            "decisions": decisions, "blocked_assumptions": blockers, "omissions": omitted,
            "review_required": ["Confirm actual permissions, resource scope and acceptance evidence",
                                "Verify mechanisms in the target environment; no production guarantee"]}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("spec", type=Path)
    args = p.parse_args()
    t = Task(**json.loads(args.spec.read_text(encoding="utf-8")))
    print(json.dumps(derive(t), ensure_ascii=False, indent=2))
if __name__ == "__main__":
    main()
