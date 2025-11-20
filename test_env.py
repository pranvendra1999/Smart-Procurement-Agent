from app.config import GEMINI_API_KEY, GEMINI_MODEL_NAME

print("GEMINI_API_KEY:", "SET" if bool(GEMINI_API_KEY) else "NOT SET")
print("GEMINI_MODEL_NAME:", GEMINI_MODEL_NAME)
