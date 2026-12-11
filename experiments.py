from dotenv import load_dotenv
from google import genai
from google.genai import types
import os

load_dotenv()  # must run BEFORE creating the client

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="Summarize this data: ...",
    config=types.GenerateContentConfig(
        system_instruction="You are a data analyst. Answer briefly.",
        max_output_tokens=1000,
    ),
)
print(response.text)