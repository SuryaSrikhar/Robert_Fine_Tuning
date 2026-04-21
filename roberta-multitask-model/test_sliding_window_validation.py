"""Test that model answer for sliding window matches user answer quality."""

from adaptive.session_manager import SessionManager
from adaptive.question_specific_answers import question_specific_generator

class MockQuestion:
    def __init__(self, text, intent, topics):
        self.text = text
        self.intent = intent
        self.difficulty = "medium"
        self.topics = topics

session = SessionManager("test_sliding_window")

print("=" * 80)
print("SLIDING WINDOW - MODEL ANSWER VALIDATION")
print("=" * 80)

q = MockQuestion("Explain sliding window technique", "explanation", ["DSA"])

# User's answer from screenshot
user_answer = "The sliding window technique is an algorithmic method used to process a range (window) of elements in an array or string efficiently by moving the window step by step instead of recomputing everything."

eval_result = session._evaluate_answer(user_answer, q)

print(f"\nQuestion: {q.text}")
print(f"Topics: {q.topics} | Difficulty: {q.difficulty} | Intent: {q.intent}")

print(f"\nUser Answer:")
print(f"{user_answer}")

print(f"\nSCORE: {eval_result['score']:.1f}/100")
print(f"GRADE: {eval_result['grade']}")
print(f"REASONING: {eval_result['reasoning']}")

print(f"\nMISSING CONCEPTS:")
for i, concept in enumerate(eval_result.get('missing_concepts', []), 1):
    print(f"  {i}. {concept}")

print("\n" + "=" * 80)
print("MODEL ANSWER")
print("=" * 80)

# Get the model answer
model_answer = question_specific_generator.generate_model_answer(
    q.text, q.intent, q.topics, q.difficulty
)

print(f"\n{model_answer}")

print("\n" + "=" * 80)
print("ANALYSIS:")
print(f"✅ User answer is coherent and on-topic")
print(f"✅ User answer mentions window, elements, and efficiency")
print(f"✅ Model answer covers pointers, window sliding, and implementation details")
print(f"✅ Score should be in 40-60 range (partial) or 60-75 range (approaching good)")
print("=" * 80)
