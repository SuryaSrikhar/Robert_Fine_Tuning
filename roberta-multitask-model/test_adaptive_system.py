"""Quick test to verify adaptive system integration."""

from __future__ import annotations

import sys
from pathlib import Path

# Add root to path
ROOT_DIR = Path(__file__).resolve().parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from adaptive.user_profile import UserProfile, UserProfileManager, TopicStats
from adaptive.adaptive_selector import QuestionDataset, AdaptiveSelector
from adaptive.session_manager import SessionManager


def test_user_profile():
    """Test user profile creation and tracking."""
    print("Testing User Profile...")
    
    profile = UserProfile(user_id="test_user")
    assert profile.current_level == "beginner"
    assert profile.overall_accuracy == 0.0
    
    # Record some attempts with scores (0-100)
    profile.record_attempt(score=100, topic="OS", intent="definition", difficulty="easy")  # Excellent
    profile.record_attempt(score=80, topic="OS", intent="explanation", difficulty="medium")  # Good
    profile.record_attempt(score=30, topic="DSA", intent="reasoning", difficulty="hard")  # Poor
    
    assert profile.total_attempted == 3
    assert abs(profile.total_correct - 2.1) < 0.1  # (100 + 80 + 30) / 100 = 2.1
    assert abs(profile.overall_accuracy - 70.0) < 0.1  # 2.1 / 3 = 70%
    
    print("✓ User profile tests passed!")


def test_topic_stats():
    """Test topic statistics."""
    print("Testing Topic Stats...")
    
    stats = TopicStats()
    assert stats.accuracy == 0.0
    assert stats.strength_level == "untested"
    
    stats.attempted = 5
    stats.correct = 4
    assert abs(stats.accuracy - 80.0) < 0.1
    assert stats.strength_level == "strong"
    
    print("✓ Topic stats tests passed!")


def test_dataset_loading():
    """Test dataset loading."""
    print("Testing Dataset Loading...")
    
    dataset = QuestionDataset()
    assert len(dataset.questions) > 0, "Dataset should have questions"
    
    # Test filtering
    os_questions = dataset.filter_by_topic("OS")
    assert len(os_questions) > 0, "Should have OS questions"
    
    easy_questions = dataset.filter_by_difficulty("easy")
    assert len(easy_questions) > 0, "Should have easy questions"
    
    print(f"✓ Dataset tests passed! (Loaded {len(dataset.questions)} questions)")


def test_adaptive_selector():
    """Test adaptive question selection."""
    print("Testing Adaptive Selector...")
    
    dataset = QuestionDataset()
    selector = AdaptiveSelector(dataset)
    profile = UserProfile(user_id="test_user")
    
    # Get a question
    question = selector.select_next_question(profile)
    assert question is not None, "Should select a question"
    assert hasattr(question, 'text')
    assert hasattr(question, 'difficulty')
    assert hasattr(question, 'intent')
    assert hasattr(question, 'topics')
    
    print("✓ Adaptive selector tests passed!")


def test_profile_persistence():
    """Test profile saving and loading."""
    print("Testing Profile Persistence...")
    
    manager = UserProfileManager(profile_dir="test_profiles")
    
    # Create and save
    profile = UserProfile(user_id="persist_test")
    profile.record_attempt(score=100, topic="OS", intent="definition", difficulty="easy")  # Perfect score
    manager.save_profile(profile)
    
    # Load
    loaded = manager.load_profile("persist_test")
    assert loaded is not None
    assert loaded.user_id == "persist_test"
    assert loaded.total_attempted == 1
    assert abs(loaded.total_correct - 1.0) < 0.01  # Score 100 / 100 = 1.0
    
    print("✓ Profile persistence tests passed!")


def main():
    """Run all tests."""
    print("="*60)
    print("Running Adaptive System Integration Tests")
    print("="*60 + "\n")
    
    try:
        test_user_profile()
        test_topic_stats()
        test_dataset_loading()
        test_adaptive_selector()
        test_profile_persistence()
        
        print("\n" + "="*60)
        print("All tests passed! ✓")
        print("="*60)
        print("\nThe adaptive system is ready to use!")
        print("Run: python main.py")
        print("  Select option 2 to start an adaptive learning session")
        
    except Exception as e:
        print(f"\n✗ Test failed with error: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    return True


if __name__ == "__main__":
    import sys
    success = main()
    sys.exit(0 if success else 1)
