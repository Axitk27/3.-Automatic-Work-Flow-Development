from dotenv import load_dotenv
from google import genai
import os

load_dotenv()  # must run BEFORE creating the client

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explain what an AI agent workflow is in two sentences.",
)

print(response.text)