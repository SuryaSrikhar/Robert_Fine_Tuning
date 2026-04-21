"""Test that questions selected after progression are medium difficulty."""

from adaptive.session_manager import SessionManager
from adaptive.user_profile import UserProfileManager
from adaptive.adaptive_selector import AdaptiveSelector, QuestionDataset
from pathlib import Path

print("=" * 80)
print("TESTING POST-PROGRESSION QUESTION SELECTION")
print("=" * 80)

# Setup
user_id = "test_progression_questions"
profile_manager = UserProfileManager()

# Clean previous profile
profile_path = profile_manager.profile_dir / f"{user_id}.json"
if profile_path.exists():
    profile_path.unlink()

# Create session and simulate 5 high-scoring questions
session = SessionManager(user_id, profile_manager=profile_manager)

class MockQuestion:
    def __init__(self, text, intent, topics, difficulty):
        self.text = text
        self.intent = intent
        self.difficulty = difficulty
        self.topics = topics

# Simulate 5 questions at easy difficulty with high scores
test_answers = [
    ("What is OS?", "definition", ["OS"], "easy",
     "An Operating System is system software that manages hardware resources and provides services to applications."),
    ("Explain paging", "explanation", ["OS"], "easy",
     "Paging works by dividing memory into equal-sized pages. When a process needs memory, the OS allocates pages as needed."),
    ("What is context switching?", "definition", ["OS"], "easy",
     "Context switching is the process of saving one process's execution state and loading another's."),
    ("Explain virtual memory", "explanation", ["OS"], "easy",
     "Virtual memory is a memory management technique that gives each process the illusion of having access to a large memory address space."),
    ("What is a process?", "definition", ["OS"], "easy",
     "A process is an instance of a program in execution. It has its own memory space and is managed by the OS."),
]

session_scores = []

print(f"\n{'='*80}")
print(f"PHASE 1: COMPLETE 5 QUESTIONS TO TRIGGER PROGRESSION")
print(f"{'='*80}")

for i, (q_text, intent, topics, difficulty, user_answer) in enumerate(test_answers, 1):
    q = MockQuestion(q_text, intent, topics, difficulty)
    eval_result = session._evaluate_answer(user_answer, q)
    score = eval_result["score"]
    session_scores.append(score)
    
    session.profile.record_attempt(
        score=score,
        topic=topics[0],
        intent=intent,
        difficulty=difficulty,
        time_seconds=0.0
    )
    
    print(f"Q{i}: {q_text[:50]}... | Score: {score:.1f}")

# Check progression
print(f"\n{'='*80}")
print(f"CHECKING PROGRESSION")
print(f"{'='*80}")
print(f"Average Score: {sum(session_scores) / len(session_scores):.1f}%")
print(f"Target Difficulty BEFORE: {session.profile.target_difficulty}")

session._check_difficulty_progression(session_scores)

print(f"Target Difficulty AFTER: {session.profile.target_difficulty}")

# Now test question selection after progression
print(f"\n{'='*80}")
print(f"PHASE 2: SELECT NEXT QUESTIONS AFTER PROGRESSION")
print(f"{'='*80}")

# Load dataset and selector
dataset = QuestionDataset()
selector = AdaptiveSelector(dataset)

print(f"\nSelecting 10 questions with updated profile...")
print(f"Profile Target Difficulty: {session.profile.target_difficulty}")

difficulty_counts = {"easy": 0, "medium": 0, "hard": 0}

for i in range(10):
    next_q = selector.select_next_question(session.profile)
    if next_q:
        difficulty_counts[next_q.difficulty] += 1
        print(f"Q{i+1}: {next_q.text[:50]}... | Difficulty: {next_q.difficulty.upper()}")
    else:
        print(f"Q{i+1}: No question selected")

# Summary
print(f"\n{'='*80}")
print(f"DIFFICULTY DISTRIBUTION OF SELECTED QUESTIONS")
print(f"{'='*80}")
print(f"Easy: {difficulty_counts['easy']}")
print(f"Medium: {difficulty_counts['medium']}")
print(f"Hard: {difficulty_counts['hard']}")
print(f"Total: {sum(difficulty_counts.values())}")

print(f"\n{'='*80}")
if difficulty_counts['medium'] > difficulty_counts['easy']:
    print(f"✅ SUCCESS: More medium difficulty questions selected!")
    print(f"   Target difficulty is being respected by adaptive_selector")
else:
    print(f"⚠️  WARNING: Medium difficulty not prioritized")
    print(f"   Easy: {difficulty_counts['easy']}, Medium: {difficulty_counts['medium']}")

print(f"{'='*80}")
