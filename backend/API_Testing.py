import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

print("API key loaded:", bool(api_key))

if not api_key:
    print("❌ GEMINI_API_KEY not found")
    exit()

client = genai.Client(api_key=api_key)

try:
    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents="Say hello in one short sentence."
    )

    print("\n✅ Gemini API is working!")
    print("Response:")
    print(response.text)

except Exception as e:
    print("\n❌ Gemini API request failed!")
    print(type(e).__name__)
    print(e)