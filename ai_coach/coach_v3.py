
import os
import streamlit as st
from dotenv import load_dotenv

from dotenv import load_dotenv
from google import genai
from google.genai import types

from ai_coach.prompts_v3 import (
    SYSTEM_PROMPT_V3,
    build_historical_coach_prompt
)

load_dotenv()

load_dotenv()

try:
    API_KEY = st.secrets.get("GEMINI_API_KEY")
except Exception:
    API_KEY = None

API_KEY = API_KEY or os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key not found. Check Streamlit Secrets or .env.")

client = genai.Client(api_key=API_KEY)

MODEL_NAME = "gemini-3.5-flash-lite"

MAX_ATTEMPTS = 3

RETRY_DELAYS = [2, 4]

FALLBACK_MESSAGE = (
    "Sorry, MatchIQ could not generate the historical "
    "match explanation right now. Please try again."
)


def is_temporary_error(error):

    error_message = str(error).lower()

    temporary_indicators = [
        "503",
        "429",
        "unavailable",
        "resource_exhausted",
        "too many requests",
        "overloaded",
        "internal server error",
        "deadline exceeded",
        "temporarily unavailable"
    ]

    return any(
        indicator in error_message
        for indicator in temporary_indicators
    )


def generate_historical_explanation(metrics, historical_situations):

    user_prompt = build_historical_coach_prompt(
        metrics,
        historical_situations
    )

    attempts = 0

    for attempt in range(1, MAX_ATTEMPTS + 1):

        attempts = attempt

        try:
            print(
                f"Gemini request attempt "
                f"{attempt}/{MAX_ATTEMPTS}"
            )

            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=user_prompt,
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_PROMPT_V3,
                    temperature=0.2
                )
            )

            if not response.text:
                raise ValueError(
                    "Gemini returned an empty response."
                )

            print("Gemini response generated successfully.")

            return response.text, attempts

        except Exception as error:

            print("Gemini API error:", error)

            if not is_temporary_error(error):
                print("Non-temporary error. Stopping retries.")
                break

            if attempt < MAX_ATTEMPTS:

                delay = RETRY_DELAYS[attempt - 1]

                print(
                    f"Temporary error. Retrying in {delay} seconds..."
                )

                time.sleep(delay)

            else:
                print("Maximum retry attempts reached.")

    return FALLBACK_MESSAGE, attempts
