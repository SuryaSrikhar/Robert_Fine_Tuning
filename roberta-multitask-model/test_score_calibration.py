"""Test scoring calibration: incoherent, partial, and good answers."""

from adaptive.session_manager import SessionManager

class MockQuestion:
    def __init__(self, text, intent, topics):
        self.text = text
        self.intent = intent
        self.difficulty = "easy"
        self.topics = topics

session = SessionManager("test_calibration")
q = MockQuestion("What is OS?", "definition", ["OS"])

print("=" * 80)
print("SCORING CALIBRATION TEST")
print("=" * 80)

test_cases = [
    # INCOHERENT (10-30)
    ('printf("hello")', "Incoherent code", 10, 30),
    ("hello world random", "Random words", 10, 30),
    
    # PARTIAL COHERENT (40-60)
    ("Operating system manages computer", "Has 1-2 keywords, basic", 40, 60),
    ("OS is important system", "Vague but coherent", 40, 60),
    
    # GOOD (75-90+)
    ("OS manages hardware and provides services to applications like memory management and process management", 
     "Multiple keywords, comprehensive", 75, 90),
    ("An operating system is system software that manages computer hardware and provides services like memory management and process scheduling",
     "Excellent definition", 80, 100),
]

results = []
for answer, description, min_expected, max_expected in test_cases:
    eval_result = session._evaluate_answer(answer, q)
    score = eval_result["score"]
    
    # Check if score is in expected range
    in_range = min_expected <= score <= max_expected
    status = "✅" if in_range else "❌"
    
    print(f"\n{status} {description}")
    print(f"   Answer: {answer[:60]}...")
    print(f"   Score: {score:.1f}/100 (expected {min_expected}-{max_expected})")
    
    results.append((description, score, min_expected, max_expected, in_range))

print("\n" + "=" * 80)
print("SUMMARY")
print("=" * 80)

passed = sum(1 for _, _, _, _, in_range in results if in_range)
total = len(results)

for desc, score, min_exp, max_exp, in_range in results:
    status = "✅" if in_range else "❌"
    print(f"{status} {desc}: {score:.1f}/100 (range {min_exp}-{max_exp})")

print(f"\nPassed: {passed}/{total}")
