
from types import SimpleNamespace

import pytest

from ai_coach.coach_v3 import is_temporary_error
import rag.answer as rag_answer


# ---------------------------------------------------------
# EXISTING ERROR DETECTION TESTS
# ---------------------------------------------------------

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


# ---------------------------------------------------------
# RAG RETRY TESTS
# ---------------------------------------------------------

def test_rag_retry_succeeds_after_one_failure(monkeypatch):
    calls = []
    delays = []

    expected_response = "Successful response"

    def fake_generate_content(**kwargs):
        calls.append(kwargs)

        if len(calls) == 1:
            raise Exception("503 UNAVAILABLE")

        return expected_response

    fake_client = SimpleNamespace(
        models=SimpleNamespace(
            generate_content=fake_generate_content
        )
    )

    monkeypatch.setattr(rag_answer, "client", fake_client)
    monkeypatch.setattr(
        rag_answer.time,
        "sleep",
        lambda seconds: delays.append(seconds)
    )

    result = rag_answer.generate_with_retry("Test prompt")

    assert result == expected_response
    assert len(calls) == 2
    assert delays == [2]


def test_rag_retry_succeeds_after_two_failures(monkeypatch):
    calls = []
    delays = []

    expected_response = "Successful response"

    def fake_generate_content(**kwargs):
        calls.append(kwargs)

        if len(calls) <= 2:
            raise Exception("503 UNAVAILABLE")

        return expected_response

    fake_client = SimpleNamespace(
        models=SimpleNamespace(
            generate_content=fake_generate_content
        )
    )

    monkeypatch.setattr(rag_answer, "client", fake_client)
    monkeypatch.setattr(
        rag_answer.time,
        "sleep",
        lambda seconds: delays.append(seconds)
    )

    result = rag_answer.generate_with_retry("Test prompt")

    assert result == expected_response
    assert len(calls) == 3
    assert delays == [2, 4]


def test_rag_retry_stops_after_three_failures(monkeypatch):
    calls = []
    delays = []

    def fake_generate_content(**kwargs):
        calls.append(kwargs)
        raise Exception("503 UNAVAILABLE")

    fake_client = SimpleNamespace(
        models=SimpleNamespace(
            generate_content=fake_generate_content
        )
    )

    monkeypatch.setattr(rag_answer, "client", fake_client)
    monkeypatch.setattr(
        rag_answer.time,
        "sleep",
        lambda seconds: delays.append(seconds)
    )

    with pytest.raises(Exception, match="503 UNAVAILABLE"):
        rag_answer.generate_with_retry("Test prompt")

    assert len(calls) == 3
    assert delays == [2, 4]


def test_rag_retry_does_not_retry_permanent_error(monkeypatch):
    calls = []
    delays = []

    def fake_generate_content(**kwargs):
        calls.append(kwargs)
        raise Exception("Invalid API key")

    fake_client = SimpleNamespace(
        models=SimpleNamespace(
            generate_content=fake_generate_content
        )
    )

    monkeypatch.setattr(rag_answer, "client", fake_client)
    monkeypatch.setattr(
        rag_answer.time,
        "sleep",
        lambda seconds: delays.append(seconds)
    )

    with pytest.raises(Exception, match="Invalid API key"):
        rag_answer.generate_with_retry("Test prompt")

    assert len(calls) == 1
    assert delays == []


# ---------------------------------------------------------
# MANUAL TEST RUNNER
# ---------------------------------------------------------

if __name__ == "__main__":
    print(
        "Run this file using pytest so that "
        "the retry tests can use monkeypatch."
    )
