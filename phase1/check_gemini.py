
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = os.getenv("GEMINI_MODEL")

print("Model:", model)
print("API key loaded:", bool(os.getenv("GEMINI_API_KEY")))

try:
    response = client.models.generate_content(
        model=model,
        contents="Say hello in one sentence."
    )
    print("SUCCESS:", response.text)

except Exception as e:
    print("ERROR TYPE:", type(e).__name__)
    print("ERROR DETAILS:", repr(e))
