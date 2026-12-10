
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types


load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found. Check your .env file."
    )

client = genai.Client(api_key=API_KEY)

EMBEDDING_MODEL = "gemini-embedding-2"
EMBEDDING_DIMENSIONS = 768


def generate_embeddings(texts):
    """
    Generate one separate embedding for each text input.

    Each text is wrapped in its own Content object.
    This prevents Gemini from combining multiple texts
    into a single embedding.
    """

    if not texts:
        return []

    contents = [
        types.Content(
            parts=[types.Part(text=text)]
        )
        for text in texts
    ]

    response = client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=contents,
        config=types.EmbedContentConfig(
            output_dimensionality=EMBEDDING_DIMENSIONS
        )
    )

    if not response.embeddings:
        raise ValueError("Gemini returned no embeddings.")

    if len(response.embeddings) != len(texts):
        raise ValueError(
            f"Expected {len(texts)} embeddings, "
            f"but Gemini returned {len(response.embeddings)}."
        )

    return [
        embedding.values
        for embedding in response.embeddings
    ]


def generate_embedding(text):
    """Generate one embedding for a single text."""

    return generate_embeddings([text])[0]


if __name__ == "__main__":

    sample_texts = [
        "task: retrieval_document | A cricket innings is the period during which a team bats.",
        "task: retrieval_document | Required run rate measures how quickly a team needs to score.",
        "task: retrieval_document | A wide delivery does not count as a legal delivery."
    ]

    print("Testing batch embeddings...")

    embeddings = generate_embeddings(sample_texts)

    print("\nBatch embedding test successful!")
    print(f"Inputs: {len(sample_texts)}")
    print(f"Embeddings generated: {len(embeddings)}")
    print(f"Dimensions per embedding: {len(embeddings[0])}")
    print(f"First five values: {embeddings[0][:5]}")
