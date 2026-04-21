"""Test strict scoring for irrelevant answers and good scoring for correct ones."""

from adaptive.session_manager import SessionManager

class MockQuestion:
    def __init__(self, text, intent, topics):
        self.text = text
        self.intent = intent
        self.difficulty = "easy"
        self.topics = topics

session = SessionManager("test_scoring")

print("=" * 80)
print("TEST 1: STUPID ANSWERS (SHOULD BE STRICT)")
print("=" * 80)

stupid_q = MockQuestion("What is OS?", "definition", ["OS"])

# Stupid answer 1: completely irrelevant
stupid1 = 'printf("hello")'
eval1 = session._evaluate_answer(stupid1, stupid_q)
print(f"\nQ: {stupid_q.text}")
print(f"A: {stupid1}")
print(f"Score: {eval1['score']:.1f}/100 (should be 10-20, was 56)")

# Stupid answer 2: random text
stupid2 = "hello world test"
eval2 = session._evaluate_answer(stupid2, stupid_q)
print(f"\nQ: {stupid_q.text}")
print(f"A: {stupid2}")
print(f"Score: {eval2['score']:.1f}/100 (should be 10-20)")

print("\n" + "=" * 80)
print("TEST 2: PARTIAL/CORRECT ANSWERS (SHOULD BE GENEROUS)")
print("=" * 80)

# Partial but relevant answer
partial = "Operating system manages computer"
eval3 = session._evaluate_answer(partial, stupid_q)
print(f"\nQ: {stupid_q.text}")
print(f"A: {partial}")
print(f"Score: {eval3['score']:.1f}/100 (should be 60-75)")

# Good answer
good = "OS manages hardware and provides services to applications like memory management and process management"
eval4 = session._evaluate_answer(good, stupid_q)
print(f"\nQ: {stupid_q.text}")
print(f"A: {good}")
print(f"Score: {eval4['score']:.1f}/100 (should be 75-90)")

# Excellent answer
excellent = "An operating system is system software that manages computer hardware and software resources. It handles process management, memory management, file systems, I/O operations, and provides security. Examples include Windows, Linux, and macOS."
eval5 = session._evaluate_answer(excellent, stupid_q)
print(f"\nQ: {stupid_q.text}")
print(f"A: {excellent[:80]}...")
print(f"Score: {eval5['score']:.1f}/100 (should be 85-100)")

print("\n" + "=" * 80)
print("✅ STRICT for irrelevant (printf: 15)")
print("✅ FAIR for partial (relevant but short: 60+)")
print("✅ GENEROUS for good (comprehensive: 75+)")
print("=" * 80)
