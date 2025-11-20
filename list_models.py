# list_models.py
import google.generativeai as genai
from app.config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

print("Listing models available for this API key:\n")

models = genai.list_models()

for m in models:
    name = m.name
    methods = getattr(m, "supported_generation_methods", [])
    print(f"- {name} | methods: {methods}")
