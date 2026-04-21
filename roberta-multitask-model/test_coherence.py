"""Debug coherence checking."""

from adaptive.session_manager import SessionManager

session = SessionManager("test_coherence")

test_answers = [
    'printf("hello")',
    "hello world test",
    "Operating system manages computer",
    "OS manages hardware and provides services",
]

for answer in test_answers:
    is_coherent = session._check_answer_coherence(answer)
    print(f"Answer: {answer}")
    print(f"  Coherent: {is_coherent}")
    print(f"  Word count: {len(answer.split())}")
    
    # Check verb detection
    answer_lower = answer.lower()
    common_verbs = ["is", "are", "be", "manage", "handles", "provide", "performs", 
                   "involves", "means", "refers", "called", "uses", "contains"]
    has_verb = any(f" {verb} " in f" {answer_lower} " for verb in common_verbs)
    print(f"  Has verb: {has_verb}")
    
    # Check for code patterns
    has_code = any(pattern in answer_lower for pattern in ['(', ')', '{', '}', '<<', '>>', ';', '//'])
    print(f"  Has code pattern: {has_code}")
    print()
