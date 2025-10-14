import google.generativeai as genai, os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
m = genai.GenerativeModel("gemini-2.0-flash")
print(m.generate_content("Hello Gemini!").text)
