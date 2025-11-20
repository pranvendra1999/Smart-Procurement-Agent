from app.config import GEMINI_API_KEY, GEMINI_MODEL_NAME
import google.generativeai as genai

print("MODEL:", GEMINI_MODEL_NAME)
print("API KEY PREFIX:", GEMINI_API_KEY[:8], "LEN:", len(GEMINI_API_KEY))

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel(GEMINI_MODEL_NAME)
resp = model.generate_content("In one sentence, describe what a smart procurement agent does.")
print("RESPONSE:", resp.text)
