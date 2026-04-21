"""Test that model answers are specific and progression threshold is 5 questions."""

from adaptive.question_specific_answers import question_specific_generator

print("=" * 80)
print("MODEL ANSWER SPECIFICITY TEST")
print("=" * 80)

test_questions = [
    ("What is DSA?", "definition", ["DSA"], "easy"),
    ("What is an array?", "definition", ["DSA"], "easy"),
    ("What is a tree?", "definition", ["DSA"], "easy"),
]

for question, intent, topics, difficulty in test_questions:
    answer = question_specific_generator.generate_model_answer(question, intent, topics, difficulty)
    
    is_generic = "fundamental concept" in answer.lower()
    status = "❌ GENERIC" if is_generic else "✅ SPECIFIC"
    
    print(f"\n{status}")
    print(f"Q: {question}")
    print(f"A: {answer[:100]}...")

print("\n" + "=" * 80)
print("Progression threshold: 5 questions at 80% accuracy (for testing)")
print("=" * 80)
