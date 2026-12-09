
from ai_coach.coach_v3 import is_temporary_error


def test_detects_503_error():
    assert is_temporary_error(
        Exception("503 UNAVAILABLE")
    ) is True


def test_detects_429_error():
    assert is_temporary_error(
        Exception("429 RESOURCE_EXHAUSTED")
    ) is True


def test_detects_temporary_server_error():
    assert is_temporary_error(
        Exception("Service temporarily unavailable")
    ) is True


def test_rejects_non_temporary_error():
    assert is_temporary_error(
        Exception("Invalid API key")
    ) is False


def test_rejects_general_error():
    assert is_temporary_error(
        Exception("Invalid request format")
    ) is False


if __name__ == "__main__":
    print("Running MatchIQ retry logic tests...")

    tests = [
        test_detects_503_error,
        test_detects_429_error,
        test_detects_temporary_server_error,
        test_rejects_non_temporary_error,
        test_rejects_general_error
    ]

    for test in tests:
        test()
        print(f"PASSED: {test.__name__}")

    print("\nAll retry logic tests passed!")
