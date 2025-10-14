import os, google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

MODEL_MAP = {
    "planner": "gemini-2.5-flash",
    "writer": "gemini-2.5-flash",
    "reviewer": "gemini-2.5-flash",
}


def gemini_chat(role):
    model = genai.GenerativeModel(MODEL_MAP.get(role, "gemini-2.5-flash"))

    def invoke(prompt):
        return model.generate_content(prompt).text

    return invoke
