
import json
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent

VECTOR_STORE_PATH = (
    PROJECT_ROOT / "data" / "rag_index" / "vector_store.json"
)


def save_vector_store(chunks):
    """
    Save text chunks and their embeddings to a JSON file.
    """

    VECTOR_STORE_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        VECTOR_STORE_PATH,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            chunks,
            file,
            ensure_ascii=False,
            indent=2
        )

    print(f"Vector store saved: {VECTOR_STORE_PATH}")
    print(f"Total records saved: {len(chunks)}")


def load_vector_store():
    """
    Load previously saved chunks and embeddings.
    """

    if not VECTOR_STORE_PATH.exists():
        raise FileNotFoundError(
            "Vector store not found. Build the index first."
        )

    with open(
        VECTOR_STORE_PATH,
        "r",
        encoding="utf-8"
    ) as file:

        chunks = json.load(file)

    return chunks


if __name__ == "__main__":

    print("========== VECTOR STORE TEST ==========")

    if VECTOR_STORE_PATH.exists():

        chunks = load_vector_store()

        print(f"Records loaded: {len(chunks)}")

    else:

        print("No vector store exists yet.")
        print("It will be created during index building.")
