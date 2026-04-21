"""Test model answer bonus - good answers should reach 90+."""

from adaptive.session_manager import SessionManager

class MockQuestion:
    def __init__(self, text, intent, topics):
        self.text = text
        self.intent = intent
        self.difficulty = "easy"
        self.topics = topics

session = SessionManager("test_model_bonus")

print("=" * 80)
print("GOOD vs EXCELLENT ANSWER SCORING TEST")
print("=" * 80)

q = MockQuestion("What is OS?", "definition", ["OS"])

# Good answer - comprehensive but different wording
good = "OS manages hardware and provides services like memory management and process management"
eval_good = session._evaluate_answer(good, q)
print(f"\n✅ GOOD ANSWER (75-80 expected):")
print(f"   A: {good}")
print(f"   Score: {eval_good['score']:.1f}/100")

# Excellent answer - closely matches model answer pattern
excellent = "An operating system is system software that manages hardware resources and provides services to applications including process management, memory management, file systems, input output, and security"
eval_excellent = session._evaluate_answer(excellent, q)
print(f"\n⭐ EXCELLENT ANSWER (85-95 expected):")
print(f"   A: {excellent}")
print(f"   Score: {eval_excellent['score']:.1f}/100")

# Best answer - very close to model answer
best = "An Operating System (OS) is system software that manages hardware resources and provides services to applications. It handles process management, memory management, file systems, input/output, and security."
eval_best = session._evaluate_answer(best, q)
print(f"\n🏆 BEST ANSWER (90+ expected):")
print(f"   A: {best}")
print(f"   Score: {eval_best['score']:.1f}/100")

print("\n" + "=" * 80)
print("SUMMARY:")
print("Good answer (3+ keywords): ~75-80")
print("Excellent answer (covers model pattern): ~85-95")
print("Best answer (matches model closely): ~90+")
print("=" * 80)
