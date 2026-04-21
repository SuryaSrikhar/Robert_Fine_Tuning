"""Full integration test of scoring system with real session."""

from adaptive.session_manager import SessionManager
from adaptive.question_dataset import QuestionDataset

dataset = QuestionDataset()
questions = dataset.load_questions()

# Find an OS definition question
os_q = None
for q in questions:
    if "operating system" in q.text.lower() and "what" in q.text.lower():
        os_q = q
        break

if not os_q:
    print("Could not find OS question")
    exit()

print("=" * 80)
print(f"Question: {os_q.text}")
print(f"Expected Intent: {os_q.intent}")
print(f"Topics: {os_q.topics}")
print("=" * 80)

session = SessionManager("integration_test")

test_cases = [
    ("printf(hello)", "Code snippet - should be harsh"),
    ("hello world random", "Random words - should be harsh"),
    ("Operating system manages computer", "Partial but coherent - should be fair"),
    ("Operating system is software that manages hardware", "Better partial - should be better"),
    ("OS is system software that manages hardware and provides services like process scheduling and memory management", "Good answer - should be high"),
    ("An operating system is fundamental system software that acts as an intermediary between users and computer hardware. It manages processor allocation, memory management, file systems, device management, and provides a user interface.", "Excellent - should be 80+"),
]

for answer, description in test_cases:
    eval_result = session._evaluate_answer(answer, os_q)
    score = eval_result["score"]
    grade = eval_result["grade"]
    
    print(f"\nAnswer: {answer}")
    print(f"Description: {description}")
    print(f"Score: {score:.1f}/100 | Grade: {grade}")
    print(f"Reasoning: {eval_result['reasoning']}")

print("\n" + "=" * 80)
print("✅ Integration test complete")
print("=" * 80)
