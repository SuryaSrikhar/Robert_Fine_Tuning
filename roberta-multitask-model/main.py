from __future__ import annotations

from inference.input_validation import invalid_question_error, is_valid_question
from inference.predict_difficulty import predict_difficulty
from inference.predict_intent import predict_intent
from inference.predict_profile import predict_question_profile
from inference.predict_topic import predict_topic


def format_topic_output(result: dict[str, object]) -> str:
    labels = result["labels"]
    if isinstance(labels, list):
        return ", ".join(labels)
    return str(labels)


def main() -> None:
    text = input("Enter a question or statement: ").strip()
    if not text:
        raise ValueError("Input text cannot be empty")
    if not is_valid_question(text):
        print(invalid_question_error()["error"])
        return

    profile_result = predict_question_profile(text)
    intent_result = predict_intent(text)
    difficulty_result = predict_difficulty(text)
    topic_result = predict_topic(text)

    print("\nPrediction Summary")
    print(f"Intent: {profile_result['intent']} ({intent_result['confidence']:.4f})")
    print(f"Difficulty: {profile_result['difficulty']} ({difficulty_result['confidence']:.4f})")
    print(f"Confidence: {profile_result['confidence']:.4f}")
    print(f"Topics: {format_topic_output(topic_result)}")


if __name__ == "__main__":
    main()
