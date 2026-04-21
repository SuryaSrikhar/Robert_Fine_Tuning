"""Debug progression system to see what's happening."""

from adaptive.session_manager import SessionManager
from adaptive.user_profile import UserProfileManager, UserProfile
from pathlib import Path

class MockQuestion:
    def __init__(self, text, intent, topics, difficulty):
        self.text = text
        self.intent = intent
        self.difficulty = difficulty
        self.topics = topics

print("=" * 80)
print("DEBUGGING PROGRESSION SYSTEM")
print("=" * 80)

# Create test profile
user_id = "debug_progression"
profile_manager = UserProfileManager()

# Delete existing profile
profile_path = profile_manager.profile_dir / f"{user_id}.json"
if profile_path.exists():
    profile_path.unlink()

# Create new session
session = SessionManager(user_id, profile_manager=profile_manager)

print(f"\n1. Initial profile state:")
print(f"   user_id: {session.profile.user_id}")
print(f"   target_difficulty: {session.profile.target_difficulty}")
print(f"   current_level (calculated): {session.profile.current_level}")

# Simulate one question
q = MockQuestion("What is OS?", "definition", ["OS"], "easy",)
user_answer = "An Operating System is system software that manages hardware resources."

print(f"\n2. Before recording attempt:")
print(f"   target_difficulty: {session.profile.target_difficulty}")

eval_result = session._evaluate_answer(user_answer, q)
score = eval_result["score"]
print(f"   Score: {score:.1f}")

# Record attempt
session.profile.record_attempt(
    score=score,
    topic="OS",
    intent="definition",
    difficulty="easy",
    time_seconds=0.0
)

print(f"\n3. After recording attempt:")
print(f"   target_difficulty: {session.profile.target_difficulty}")
print(f"   total_attempted: {session.profile.total_attempted}")
print(f"   overall_accuracy: {session.profile.overall_accuracy:.1f}%")

# Now simulate 4 more questions to reach 5
test_answers = [
    ("Explain paging", "explanation", ["OS"], "easy",
     "Paging works by dividing memory into equal-sized pages."),
    ("What is context switching?", "definition", ["OS"], "easy",
     "Context switching is the process of saving one process's execution state."),
    ("Explain virtual memory", "explanation", ["OS"], "easy",
     "Virtual memory is a memory management technique."),
    ("What is a process?", "definition", ["OS"], "easy",
     "A process is an instance of a program in execution."),
]

session_scores = [score]
for q_text, intent, topics, difficulty, user_answer in test_answers:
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
    
    print(f"\n4. After recording question {len(session_scores)}:")
    print(f"   Score: {score:.1f}")
    print(f"   target_difficulty: {session.profile.target_difficulty}")
    print(f"   total_attempted: {session.profile.total_attempted}")
    print(f"   overall_accuracy: {session.profile.overall_accuracy:.1f}%")

# Now check progression
print(f"\n5. Before checking progression:")
print(f"   session_scores: {[f'{s:.1f}' for s in session_scores]}")
print(f"   recent_accuracy: {sum(session_scores) / len(session_scores):.1f}%")
print(f"   target_difficulty: {session.profile.target_difficulty}")

print(f"\n6. Calling _check_difficulty_progression()...")
session._check_difficulty_progression(session_scores)

print(f"\n7. After checking progression:")
print(f"   target_difficulty: {session.profile.target_difficulty}")
