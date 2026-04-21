"""Final comprehensive test of all model answers across all topics."""

from adaptive.question_specific_answers import question_specific_generator

print("=" * 80)
print("FINAL COMPREHENSIVE MODEL ANSWER TEST - ALL TOPICS")
print("=" * 80)

test_questions = [
    # DSA
    ("Explain sliding window technique", "explanation", ["DSA"], "medium"),
    ("What is dynamic programming?", "definition", ["DSA"], "hard"),
    
    # OS
    ("What is paging?", "definition", ["OS"], "medium"),
    ("What is a process?", "definition", ["OS"], "easy"),
    ("Explain how process scheduling works", "explanation", ["OS"], "medium"),
    ("What is context switching?", "definition", ["OS"], "medium"),
    
    # OOP
    ("What is encapsulation?", "definition", ["OOP"], "medium"),
    ("Explain inheritance", "explanation", ["OOP"], "medium"),
    ("What is polymorphism?", "definition", ["OOP"], "medium"),
    
    # DBMS
    ("What is SQL?", "definition", ["DBMS"], "easy"),
    ("What is normalization?", "definition", ["DBMS"], "medium"),
    ("Explain indexing", "explanation", ["DBMS"], "medium"),
    
    # CN
    ("What is OSI model?", "definition", ["CN"], "medium"),
    ("Explain DNS", "explanation", ["CN"], "medium"),
]

passed = 0
failed = 0

for question, intent, topics, difficulty in test_questions:
    answer = question_specific_generator.generate_model_answer(question, intent, topics, difficulty)
    
    # Check if answer is specific
    is_generic = "fundamental concept" in answer.lower()
    is_specific = not is_generic
    
    # Check if answer is adequately long
    is_lengthy = len(answer.split()) > 20
    
    if is_specific and is_lengthy:
        status = "✅ PASS"
        passed += 1
    else:
        status = "❌ FAIL"
        failed += 1
    
    print(f"\n{status} | {question}")
    print(f"     Answer: {answer[:100]}...")

print("\n" + "=" * 80)
print("RESULTS")
print("=" * 80)
print(f"✅ Passed: {passed}/{len(test_questions)}")
print(f"❌ Failed: {failed}/{len(test_questions)}")

if failed == 0:
    print("\n🎉 ALL TESTS PASSED! Model answers are working correctly.")
    print("\nAll answers are:")
    print("  - Question-specific (not generic)")
    print("  - Adequately detailed")
    print("  - Covering all major topics (DSA, OS, OOP, DBMS, CN)")
else:
    print(f"\n⚠️ {failed} tests failed - please check the answers above")
