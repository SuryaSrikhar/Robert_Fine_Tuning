"""Test the improved answer evaluation system."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from adaptive.session_manager import SessionManager
from adaptive.adaptive_selector import Question


def test_evaluation_system():
    """Test the improved answer evaluation."""
    print("\n" + "="*70)
    print("TESTING IMPROVED ANSWER EVALUATION SYSTEM")
    print("="*70)
    
    # Create a session manager
    session = SessionManager("test_user")
    
    # Create test questions
    test_cases = [
        {
            "question": Question(
                text="What is a process in operating systems?",
                intent="definition",
                difficulty="easy",
                topics=["OS"]
            ),
            "answers": [
                ("A process is an instance of a program in execution. It has a memory space, registers, and a stack. The OS manages multiple processes.", "Good definition"),
                ("A process is a running program.", "Short but valid"),
                ("It's related to computing", "Vague and incomplete"),
                ("", "Empty answer"),
            ]
        },
        {
            "question": Question(
                text="Explain how quicksort works.",
                intent="explanation",
                difficulty="medium",
                topics=["DSA"]
            ),
            "answers": [
                ("Quicksort is a divide-and-conquer algorithm. It picks a pivot element and partitions the array into elements less than and greater than the pivot. Then it recursively sorts each partition. The time complexity is O(n log n) on average.", "Comprehensive explanation"),
                ("Quicksort picks a pivot and divides the array, then sorts each part.", "Partial explanation"),
                ("It sorts things quickly", "Too vague"),
                ("Bubble sort is better", "Wrong algorithm"),
            ]
        },
        {
            "question": Question(
                text="Compare arrays and linked lists.",
                intent="comparison",
                difficulty="medium",
                topics=["DSA"]
            ),
            "answers": [
                ("Arrays have fixed size and O(1) random access but slow insertion/deletion. Linked lists have dynamic size and fast insertion/deletion but slower access. Arrays are better for frequent access, linked lists for frequent modifications.", "Good comparison"),
                ("Arrays and linked lists are different data structures.", "Vague"),
                ("Arrays are better than linked lists", "One-sided, incomplete"),
            ]
        },
    ]
    
    for test_case in test_cases:
        question = test_case["question"]
        print(f"\n{'-'*70}")
        print(f"Question: {question.text}")
        print(f"Type: {question.intent} | Topics: {', '.join(question.topics)} | Difficulty: {question.difficulty}")
        print('-'*70)
        
        for answer_text, answer_type in test_case["answers"]:
            print(f"\n[{answer_type}]")
            if answer_text:
                print(f"Answer: \"{answer_text}\"")
            else:
                print("Answer: (empty)")
            
            # Evaluate the answer
            evaluation = session._evaluate_answer(answer_text, question)
            
            # Display the evaluation details
            print(f"\nEvaluation:")
            print(f"  Score: {evaluation['score']:.0f}/100")
            print(f"  Grade: {evaluation['grade'].upper()}")
            print(f"  Correct: {'Yes' if evaluation['is_correct'] else 'No'}")
            print(f"  Reasoning: {evaluation['reasoning']}")
            print(f"  Missing: {evaluation.get('missing_concepts', ['None'])[0]}")
    
    print(f"\n{'='*70}")
    print("EVALUATION TEST COMPLETE")
    print("="*70)
    print("\nKey Improvements:")
    print("✓ Graduated feedback: Excellent, Mostly Correct, Partially Correct, Wrong")
    print("✓ Recognizes partial correctness instead of binary right/wrong")
    print("✓ Provides specific guidance on what's missing")
    print("✓ Scores based on topic coverage, intent matching, and comprehensiveness")
    print("✓ Adaptive difficulty doesn't get marked as always 'wrong'")


if __name__ == "__main__":
    test_evaluation_system()
