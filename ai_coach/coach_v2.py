
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from ai_coach.prompts_v2 import SYSTEM_PROMPT_V2
from ai_coach.prompts import build_coach_prompt

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key not found. Check your .env file.")

client = genai.Client(api_key=API_KEY)


def generate_match_explanation_v2(metrics):
    user_prompt = build_coach_prompt(metrics)

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=user_prompt,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT_V2,
                temperature=0.3
            )
        )

        if not response.text:
            raise ValueError("Gemini returned an empty response.")

        return response.text

    except Exception as error:
        print("Gemini API error:", error)
        return None
