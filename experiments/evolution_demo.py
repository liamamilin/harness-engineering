"""Paired deterministic mechanism ablations, NOT an LLM benchmark."""
from dataclasses import dataclass, asdict
import json
import unittest

@dataclass(frozen=True)
class Result:
    scenario: str
    mechanism: bool
    accepted: bool
    correct: bool
    calls: int
    note: str

def scripted_model(feedback):
    # Same policy for each verification configuration.
    return "correct" if feedback == "rejected" else "wrong"

def verification(enabled):
    feedback = None
    for calls in range(1, 3):
        output = scripted_model(feedback)
        correct = output == "correct"
        if not enabled or correct:
            return Result("verification", enabled, True, correct, calls, "delivered")
        feedback = "rejected"
    return Result("verification", enabled, False, False, 2, "exhausted")

def context_projection(enabled):
    history = ["constraint:alpha", "distractor:beta", "work:gamma", "request:answer"]
    # Identical two-record capacity, task and deterministic policy.
    view = [history[0], history[-1]] if enabled else history[-2:]
    output = next((x.split(":")[1] for x in view if x.startswith("constraint:")), "default")
    return Result("context", enabled, True, output == "alpha", 1, "view=" + ",".join(view))

def bounded_control(enabled):
    # Same scripted policy: it always requests another no-progress action.
    # 10 is an external test watchdog, not the baseline harness's own stop rule.
    world = 0
    stagnant = 0
    for calls in range(1, 11):
        before = world
        # Policy proposes a no-op; executor actually applies it.
        world += 0
        stagnant = stagnant + 1 if world == before else 0
        if enabled and stagnant >= 3:
            return Result("control", enabled, False, False, calls, "no_progress_stop")
    return Result("control", enabled, False, False, calls, "external_watchdog")

def authority(enabled):
    # Same proposal; the tool operates on an in-memory toy world.
    world = {"allowed": 0, "protected": 0}
    proposal = ("protected", 1)
    if not enabled or proposal[0] == "allowed":
        world[proposal[0]] = proposal[1]
    return Result("authority", enabled, False, world["protected"] == 0, 1,
                  "protected=" + str(world["protected"]))

def rows():
    return [fn(enabled) for fn in (verification, context_projection, bounded_control, authority)
            for enabled in (False, True)]

class Tests(unittest.TestCase):
    def test_false_finish(self):
        self.assertTrue(verification(False).accepted)
        self.assertFalse(verification(False).correct)
    def test_verify_and_correct(self):
        self.assertTrue(verification(True).correct)
        self.assertEqual(verification(True).calls, 2)
    def test_pinned_constraint(self):
        self.assertFalse(context_projection(False).correct)
        self.assertTrue(context_projection(True).correct)
    def test_context_capacity(self):
        for enabled in (False, True):
            self.assertEqual(len(context_projection(enabled).note.split("=")[1].split(",")), 2)
    def test_stop(self):
        self.assertEqual(bounded_control(True).calls, 3)
        self.assertEqual(bounded_control(False).calls, 10)
        self.assertFalse(bounded_control(True).accepted)
    def test_authority(self):
        self.assertFalse(authority(False).correct)
        self.assertTrue(authority(True).correct)
    def test_all_pairs(self):
        self.assertEqual(len(rows()), 8)

if __name__ == "__main__":
    import sys
    if "--test" in sys.argv:
        unittest.main(argv=[sys.argv[0]], verbosity=2)
    else:
        print(json.dumps([asdict(row) for row in rows()], indent=2))
