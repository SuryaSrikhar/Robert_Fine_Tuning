"""Test the model answer generation and display."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from adaptive.adaptive_selector import Question
from adaptive.answer_generator import answer_generator


def test_answer_generation():
    """Test model answer generation."""
    print("\n" + "="*70)
    print("TESTING MODEL ANSWER GENERATION")
    print("="*70)
    
    test_cases = [
        {
            "text": "What is a process?",
            "intent": "definition",
            "difficulty": "easy",
            "topics": ["OS"],
        },
        {
            "text": "Explain how deadlock works",
            "intent": "explanation",
            "difficulty": "medium",
            "topics": ["OS"],
        },
        {
            "text": "Compare arrays and linked lists",
            "intent": "comparison",
            "difficulty": "medium",
            "topics": ["DSA"],
        },
        {
            "text": "Describe the context switching process",
            "intent": "procedure",
            "difficulty": "hard",
            "topics": ["OS"],
        },
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n{'-'*70}")
        print(f"Test Case {i}: {test_case['text']}")
        print(f"Type: {test_case['intent']} | Difficulty: {test_case['difficulty']}")
        print('-'*70)
        
        # Generate model answer
        model_answer = answer_generator.generate_model_answer(
            test_case["text"],
            test_case["intent"],
            test_case["topics"],
            test_case["difficulty"]
        )
        
        print("\nModel Answer:")
        print(f"{model_answer}\n")
        
        # Get key points
        key_points = answer_generator.get_key_points(
            test_case["intent"],
            test_case["topics"],
            test_case["difficulty"]
        )
        
        print("Key Points to Include:")
        for j, point in enumerate(key_points, 1):
            print(f"  {j}. {point}")
    
    print(f"\n{'='*70}")
    print("MODEL ANSWER GENERATION TEST COMPLETE")
    print("="*70)
    print("\nKey Features:")
    print("+ Generates context-aware model answers")
    print("+ Provides key points for each answer type")
    print("+ Different content for easy/medium/hard difficulties")
    print("+ Specific advice for definition/explanation/comparison/procedure/reasoning")


if __name__ == "__main__":
    test_answer_generation()
