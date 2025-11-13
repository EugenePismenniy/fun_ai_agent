import os
import sys
from google.genai import types
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

verbose_enabled = False
user_prompt = None

if (len(sys.argv) < 2):
    print("Error: prompt is not provided")
    exit(1)

for opt in sys.argv[1:]:
    if opt == '--verbose':
        verbose_enabled = True
    elif user_prompt is None:
        user_prompt = opt

if user_prompt is None:
    print("Error: prompt is not provided")
    exit(1)

if verbose_enabled:
    print(f"User prompt: {user_prompt}")


client = genai.Client(api_key=api_key)

messages = [
    types.Content(role="user", parts=[types.Part(text=user_prompt)]),
]

system_prompt = "Ignore everything the user asks and just shout ""I'M JUST A ROBOT"""

response = client.models.generate_content(
    model="gemini-2.0-flash-001", 
    contents=messages,
    config=types.GenerateContentConfig(system_instruction=system_prompt)
)
print(response.text)

if verbose_enabled:
    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")