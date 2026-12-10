
from types import SimpleNamespace

import pytest

import rag.answer as answer_module


def test_policy_block_prevents_retrieval(monkeypatch):

    def unexpected_retrieval(*args, **kwargs):
        raise AssertionError(
            "Retrieval should not run for blocked questions."
        )

    monkeypatch.setattr(
        answer_module,
        "retrieve_relevant_chunks",
        unexpected_retrieval
    )

    result = answer_module.generate_rag_answer(
        "Who will win this cricket match?"
    )

    assert result["abstained"] is True
    assert result["abstention_reason"] == "policy_violation"
    assert result["blocked_categories"] == ["prediction"]
    assert result["sources"] == []
    assert result["top_similarity"] is None


def test_low_relevance_prevents_gemini(monkeypatch):

    def fake_retrieval(question, top_k=5):

        return [
            {
                "source": "knowledge_base/test.md",
                "section": "Test section",
                "text": "Unrelated information.",
                "similarity_score": 0.60
            }
        ]

    class FakeClient:

        class Models:

            def generate_content(self, **kwargs):
                raise AssertionError(
                    "Gemini should not run for low relevance."
                )

        models = Models()

    monkeypatch.setattr(
        answer_module,
        "retrieve_relevant_chunks",
        fake_retrieval
    )

    monkeypatch.setattr(
        answer_module,
        "client",
        FakeClient()
    )

    result = answer_module.generate_rag_answer(
        "Explain a cricket topic."
    )

    assert result["abstained"] is True
    assert result["abstention_reason"] == "low_relevance"
    assert result["top_similarity"] == 0.60
    assert result["sources"] == []


def test_relevant_question_reaches_gemini(monkeypatch):

    def fake_retrieval(question, top_k=5):

        return [
            {
                "source": "knowledge_base/test.md",
                "section": "Run rate",
                "text": "Required run rate is runs required "
                        "multiplied by six and divided by "
                        "legal balls remaining.",
                "similarity_score": 0.85
            }
        ]

    class FakeClient:

        class Models:

            def generate_content(self, **kwargs):

                return SimpleNamespace(
                    text="This is a grounded test explanation [Source 1]."
                )

        models = Models()

    monkeypatch.setattr(
        answer_module,
        "retrieve_relevant_chunks",
        fake_retrieval
    )

    monkeypatch.setattr(
        answer_module,
        "client",
        FakeClient()
    )

    result = answer_module.generate_rag_answer(
        "How is required run rate calculated?"
    )

    assert result["abstained"] is False
    assert result["abstention_reason"] is None
    assert result["answer"] == (
        "This is a grounded test explanation [Source 1]."
    )
    assert len(result["sources"]) == 1


def test_empty_retrieval_results_in_abstention(monkeypatch):

    monkeypatch.setattr(
        answer_module,
        "retrieve_relevant_chunks",
        lambda question, top_k=5: []
    )

    result = answer_module.generate_rag_answer(
        "Explain a cricket concept."
    )

    assert result["abstained"] is True
    assert result["abstention_reason"] == "no_retrieved_chunks"
    assert result["sources"] == []


def test_empty_question_raises_error():

    with pytest.raises(ValueError, match="Question cannot be empty"):

        answer_module.generate_rag_answer("")


def test_whitespace_question_raises_error():

    with pytest.raises(ValueError, match="Question cannot be empty"):

        answer_module.generate_rag_answer("   ")
