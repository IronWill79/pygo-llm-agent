from config import AGENT_MAX_CALL_LOOP
from dotenv import load_dotenv
from functions.call_function import call_function
from functions.get_file_content import schema_get_file_content
from functions.get_files_info import schema_get_files_info
from functions.run_python import schema_run_python_file
from functions.write_file import schema_write_file
from google import genai
from google.genai import types
import os
import sys

available_functions = types.Tool(
    function_declarations=[
        schema_get_file_content,
        schema_get_files_info,
        schema_run_python_file,
        schema_write_file,
    ],
)
model_name = "gemini-2.0-flash-001"
system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

def main():
    if len(sys.argv) < 2:
        print("Usage: uv run main.py <request> [--verbose]")
        sys.exit(1)
    user_prompt = sys.argv[1]
    verbose = False
    if len(sys.argv) == 3 and sys.argv[2] == "--verbose":
        verbose = True
    
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]
    for i in range(0, AGENT_MAX_CALL_LOOP):
        try:
            response = client.models.generate_content(
                model=model_name,
                contents=messages,
                config=types.GenerateContentConfig(
                    system_instruction=system_prompt,
                    tools=[available_functions],
                ),
            )

            for candidate in response.candidates:
                messages.append(candidate.content)
            
            if verbose:
                print(f"User prompt: {user_prompt}")
            if response.function_calls:
                for function_call in response.function_calls:
                    function_result = call_function(function_call, verbose)
                    if len(function_result.parts) < 1 or not function_result.parts[0].function_response or not function_result.parts[0].function_response.response:
                        raise Exception(f"Invalid function call response")
                    if verbose:
                        print(f"-> {function_result.parts[0].function_response.response}")

                    messages.append(types.Content(
                        role="user",
                        parts=function_result.parts
                    ))
            else:
                print(response.text)
                break
        except Exception as e:
            print(f"Error: {e}")
    if verbose:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")


if __name__ == "__main__":
    main()
