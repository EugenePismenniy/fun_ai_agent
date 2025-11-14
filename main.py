import os
import sys
from google.genai import types
from dotenv import load_dotenv
from google import genai

from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file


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

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file,
    ]
)

messages = [
    types.Content(role="user", parts=[types.Part(text=user_prompt)]),
]

system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

response = client.models.generate_content(
    model="gemini-2.0-flash-001", 
    contents=messages,
    config=types.GenerateContentConfig(
        tools=[available_functions], system_instruction=system_prompt
    )
)

function_calls = response.function_calls
if function_calls is not None:
    for fun_call in function_calls:
        print(f"Calling function: {fun_call.name}({fun_call.args})")
else:
    print(response.text)


if verbose_enabled:
    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")