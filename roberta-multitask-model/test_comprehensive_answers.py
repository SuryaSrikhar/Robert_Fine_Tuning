"""Comprehensive test of model answer generation for various questions."""

from adaptive.question_specific_answers import question_specific_generator

print("=" * 80)
print("COMPREHENSIVE MODEL ANSWER TEST")
print("=" * 80)

test_questions = [
    # Sliding Window variations
    ("What is sliding window technique?", "definition", ["DSA"], "medium"),
    ("Explain sliding window technique", "explanation", ["DSA"], "medium"),
    ("Describe the sliding window approach", "explanation", ["DSA"], "hard"),
    
    # Two Pointers
    ("What is two pointer technique?", "definition", ["DSA"], "medium"),
    ("Explain two pointer technique", "explanation", ["DSA"], "medium"),
    
    # Binary Search
    ("What is binary search?", "definition", ["DSA"], "easy"),
    ("Explain how binary search works", "explanation", ["DSA"], "medium"),
    
    # Recursion
    ("What is recursion?", "definition", ["DSA"], "easy"),
    ("Explain recursion", "explanation", ["DSA"], "medium"),
    
    # Dynamic Programming
    ("What is dynamic programming?", "definition", ["DSA"], "hard"),
    ("Explain dynamic programming", "explanation", ["DSA"], "hard"),
    
    # Sorting
    ("What is sorting?", "definition", ["DSA"], "easy"),
    ("Explain merge sort", "explanation", ["DSA"], "medium"),
    ("Explain quick sort", "explanation", ["DSA"], "medium"),
    
    # Hash Tables
    ("What is a hash table?", "definition", ["DSA"], "medium"),
    ("Explain how hash tables work", "explanation", ["DSA"], "medium"),
]

results = []
for question, intent, topics, difficulty in test_questions:
    answer = question_specific_generator.generate_model_answer(question, intent, topics, difficulty)
    
    # Check if answer is generic (should NOT contain "fundamental concept")
    is_generic = "fundamental concept" in answer.lower()
    is_specific = not is_generic
    
    status = "✅ SPECIFIC" if is_specific else "❌ GENERIC"
    
    # Check answer length (should be reasonably long, not 1-2 sentences)
    is_lengthy = len(answer.split()) > 30
    
    print(f"\n{status} | Length: {'✅ Good' if is_lengthy else '⚠️ Short'}")
    print(f"Q: {question}")
    print(f"A: {answer[:120]}...")
    
    results.append((question, is_specific, is_lengthy))

print("\n" + "=" * 80)
print("SUMMARY")
print("=" * 80)

specific_count = sum(1 for _, is_spec, _ in results if is_spec)
lengthy_count = sum(1 for _, _, is_len in results if is_len)

print(f"✅ Specific answers: {specific_count}/{len(results)}")
print(f"✅ Lengthy answers: {lengthy_count}/{len(results)}")
print(f"\nAll answers should be ✅ SPECIFIC and ✅ Good length")

if specific_count == len(results) and lengthy_count == len(results):
    print("\n🎉 ALL TESTS PASSED!")
else:
    print(f"\n⚠️ Some issues found - fix needed")
    for question, is_spec, is_len in results:
        if not is_spec or not is_len:
            print(f"  - {question}")
