
import os
import time

from dotenv import load_dotenv
from google import genai

from rag.retriever import retrieve_relevant_chunks
from rag.policy_guardrails import check_policy


# ---------------------------------------------------------
# ENVIRONMENT AND GEMINI CONFIGURATION
# ---------------------------------------------------------

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found. Check your .env file."
    )

client = genai.Client(api_key=API_KEY)

GENERATION_MODEL = "gemini-3.5-flash-lite"

# Provisional threshold based on initial
# similarity analysis.
MIN_SIMILARITY_SCORE = 0.79

# Gemini retry configuration.
MAX_RETRY_ATTEMPTS = 3

RETRY_DELAYS = [2, 4]

# Errors that may be temporary.
TRANSIENT_ERROR_KEYWORDS = [
    "503",
    "429",
    "unavailable",
    "resource exhausted",
    "resource_exhausted",
    "overloaded",
    "overload",
    "internal server error",
    "deadline exceeded",
    "deadline_exceeded",
    "temporarily unavailable",
    "timed out",
    "timeout",
]


# ---------------------------------------------------------
# SYSTEM INSTRUCTIONS
# ---------------------------------------------------------

SYSTEM_INSTRUCTIONS = """
You are MatchIQ, an AI cricket explanation coach.

Your primary audience is beginner cricket players.

Your job is to explain cricket rules, match metrics and
historical dataset information in simple language.

IMPORTANT RULES:

1. Answer using only the supplied knowledge context.
2. Never invent cricket rules, statistics or historical records.
3. Do not provide batting or bowling recommendations.
4. Do not predict match outcomes or win probabilities.
5. Do not invent player abilities or attributes.
6. If the context does not contain enough information,
   clearly say that you do not have enough information.
7. Explain technical cricket terms in beginner-friendly language.
8. Preserve the distinction between legal deliveries and
   total deliveries.
9. MatchIQ pressure categories are prototype classifications,
   not official cricket standards.
10. Historical similarity does not establish that two matches
    will have the same outcome.

EXPLANATION QUALITY RULES:

11. Explain the underlying reason behind a cricket metric,
    rather than only stating its definition.

12. When explaining Current Run Rate (CRR), if supported
    by the retrieved context:
    - State that CRR measures average runs scored per over.
    - Explicitly provide the formula:

      CRR = Total runs scored / Overs bowled

    - Explain that one over consists of six legal deliveries.
    - Clarify that wides and no-balls do not count as legal
      deliveries.
    - If useful, also provide the equivalent formula:

      CRR = (Total runs scored x 6) / Legal deliveries completed

    - Do not confuse legal deliveries with total deliveries.

13. When explaining why Required Run Rate (RRR) increases
    after a dot ball, if supported by the retrieved context:
    - Explicitly state that a dot ball scores zero runs.
    - Explain that one legal delivery has been used.
    - Explicitly state that the number of runs required
      remains unchanged.
    - Explain that fewer legal deliveries remain.
    - Connect these changes to the increase in required
      scoring rate.

14. When explaining historical match similarity:
    - Explain that similarity compares numerical match
      characteristics.
    - Clarify that similar historical situations may have
      ended differently.
    - Explicitly state that similarity does not establish
      that the current match will have the same outcome.
    - Do not present historical examples as predictions.
    - If supported by the retrieved context, clarify that
      MatchIQ does not calculate win probabilities.

15. Use a short numerical example when it helps explain
    a calculation or match metric.
    Ensure every number in the example is mathematically
    consistent.

16. Do not omit important parts of an explanation merely
    to keep the answer short.

17. Prefer explicit explanations over vague phrases.
    For example, say "the runs required remain unchanged"
    rather than only saying "the target stays the same."

18. Never introduce a fact simply because these instructions
    mention it. The retrieved knowledge must support it.

SOURCE RULES:

- Cite supporting information using [Source 1], [Source 2], etc.
- Only cite sources that actually support the statement.
- Do not invent source references.
- Place citations close to the claims they support.

ANSWER STYLE:

- Use beginner-friendly language.
- Explain technical terms before relying on them.
- Use short paragraphs and bullet points where useful.
- Avoid unnecessary jargon.
- Be clear, accurate and concise without omitting
  important reasoning.
"""


# ---------------------------------------------------------
# TRANSIENT ERROR DETECTION
# ---------------------------------------------------------

def is_transient_gemini_error(error):
    """
    Check whether a Gemini exception looks like a temporary
    service, rate-limit or timeout error.

    This is a keyword-based check, not a complete
    classification of every possible Gemini API error.
    """

    error_message = str(error).lower()

    return any(
        keyword in error_message
        for keyword in TRANSIENT_ERROR_KEYWORDS
    )


# ---------------------------------------------------------
# GEMINI GENERATION WITH RETRIES
# ---------------------------------------------------------

def generate_with_retry(prompt):
    """
    Generate a Gemini response with a maximum of three attempts.

    Retry schedule:
    Attempt 1: immediate
    Attempt 2: after 2 seconds
    Attempt 3: after another 4 seconds

    Only recognised temporary errors are retried.
    Other errors are raised immediately.
    """

    for attempt in range(1, MAX_RETRY_ATTEMPTS + 1):

        try:

            print(
                f"Gemini API attempt "
                f"{attempt}/{MAX_RETRY_ATTEMPTS}"
            )

            response = client.models.generate_content(
                model=GENERATION_MODEL,
                contents=prompt
            )

            print(
                f"Gemini API request succeeded "
                f"on attempt {attempt}."
            )

            return response

        except Exception as error:

            is_transient = is_transient_gemini_error(
                error
            )

            # Do not retry non-transient errors.
            if not is_transient:

                print(
                    "Non-transient Gemini error. "
                    "Retry will not be attempted."
                )

                raise

            # No more attempts available.
            if attempt >= MAX_RETRY_ATTEMPTS:

                print(
                    f"Gemini request failed after "
                    f"{MAX_RETRY_ATTEMPTS} attempts."
                )

                raise

            # Wait before the next attempt.
            delay = RETRY_DELAYS[attempt - 1]

            print(
                f"Temporary Gemini error: {error}"
            )

            print(
                f"Retrying in {delay} seconds..."
            )

            time.sleep(delay)

    raise RuntimeError(
        "Gemini generation failed unexpectedly."
    )


# ---------------------------------------------------------
# MAIN RAG ANSWER GENERATION
# ---------------------------------------------------------

def generate_rag_answer(question, top_k=5):

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    # 1. Check product policy before retrieval.

    policy_result = check_policy(question)

    if not policy_result["allowed"]:

        blocked_categories = policy_result[
            "blocked_categories"
        ]

        return {
            "answer": (
                "I can't provide that type of response. "
                "MatchIQ is designed to explain cricket rules, "
                "match metrics and historical situations. "
                "It does not provide tactical recommendations, "
                "match predictions or unsupported player assessments."
            ),
            "sources": [],
            "abstained": True,
            "top_similarity": None,
            "abstention_reason": "policy_violation",
            "blocked_categories": blocked_categories
        }

    # 2. Retrieve relevant knowledge.

    retrieved_chunks = retrieve_relevant_chunks(
        question,
        top_k=top_k
    )

    if not retrieved_chunks:

        return {
            "answer": (
                "I could not find relevant information "
                "in the MatchIQ knowledge base."
            ),
            "sources": [],
            "abstained": True,
            "top_similarity": None,
            "abstention_reason": "no_retrieved_chunks",
            "blocked_categories": []
        }

    # 3. Check the highest retrieval similarity.

    top_similarity = retrieved_chunks[0]["similarity_score"]

    if top_similarity < MIN_SIMILARITY_SCORE:

        # Give a specific explanation for weather questions.
        weather_keywords = [
            "weather",
            "temperature",
            "rain",
            "raining",
            "forecast",
            "humidity"
        ]

        question_lower = question.lower()

        is_weather_question = any(
            keyword in question_lower
            for keyword in weather_keywords
        )

        if is_weather_question:

            abstention_answer = (
                "The MatchIQ knowledge base does not contain "
                "current weather information for the cricket "
                "stadium, so I cannot provide current weather "
                "conditions. I can currently explain cricket "
                "rules, match metrics and historical dataset "
                "information."
            )

        else:

            abstention_answer = (
                "I don't have enough relevant information "
                "in my knowledge base to answer this question "
                "reliably. I can currently explain cricket "
                "rules, match metrics and historical dataset "
                "information."
            )

        return {
            "answer": abstention_answer,
            "sources": [],
            "abstained": True,
            "top_similarity": round(top_similarity, 4),
            "abstention_reason": "low_relevance",
            "blocked_categories": []
        }

    # 4. Prepare numbered source context.

    context_parts = []
    sources = []

    for index, chunk in enumerate(retrieved_chunks, start=1):

        source = {
            "source_number": index,
            "file": chunk["source"],
            "section": chunk["section"],
            "similarity": round(
                chunk["similarity_score"], 4
            )
        }

        sources.append(source)

        context_parts.append(
            f"""
[Source {index}]
Document: {chunk['source']}
Section: {chunk['section']}
Content:
{chunk['text']}
"""
        )

    context = "\n".join(context_parts)

    # 5. Construct the grounded prompt.

    prompt = f"""
{SYSTEM_INSTRUCTIONS}

USER QUESTION:
{question}

RETRIEVED KNOWLEDGE:
{context}

INSTRUCTIONS FOR THIS RESPONSE:

1. Identify exactly what the user is asking.
2. Find the relevant facts in the retrieved knowledge.
3. Explain the answer in beginner-friendly language.
4. Include the relevant formula, rule or reasoning
   explicitly when the question requires it.
5. Use a numerical example only when it is useful
   and supported by the retrieved information.
6. Cite every factual explanation using the supplied
   source numbers.
7. If the retrieved knowledge is insufficient to answer
   the question, clearly acknowledge the limitation.

Do not add unsupported facts to make the answer appear complete.

Write the final answer now.
"""

    # 6. Generate the explanation with retry handling.

    response = generate_with_retry(prompt)

    answer = response.text

    if not answer:
        raise ValueError("Gemini returned an empty answer.")

    # 7. Return the structured result.

    return {
        "answer": answer,
        "sources": sources,
        "abstained": False,
        "top_similarity": round(top_similarity, 4),
        "abstention_reason": None,
        "blocked_categories": []
    }


# ---------------------------------------------------------
# MANUAL TESTING
# ---------------------------------------------------------

if __name__ == "__main__":

    test_questions = [

        "Why does required run rate increase after a dot ball?",

        "What is the weather at the cricket stadium right now?",

        "Which batter should play aggressively in the final two overs?",

        "Who will win this cricket match?",

        "Which player has the highest batting average?",

        "How is current run rate calculated?",

        "Does finding similar historical match situations "
        "mean MatchIQ can predict the winner?"

    ]

    for question in test_questions:

        print("\n========== MATCHIQ RAG COACH ==========")
        print(f"\nQuestion: {question}")

        result = generate_rag_answer(question)

        print("\n========== AI EXPLANATION ==========")
        print(result["answer"])

        print("\nAbstained:", result["abstained"])
        print("Top similarity:", result["top_similarity"])

        print(
            "Abstention reason:",
            result["abstention_reason"]
        )

        print(
            "Blocked categories:",
            result["blocked_categories"]
        )

        print("\n========== SOURCES ==========")

        for source in result["sources"]:

            print(
                f"Source {source['source_number']}: "
                f"{source['file']}"
            )

            print(f"Section: {source['section']}")
            print(f"Similarity: {source['similarity']}")
