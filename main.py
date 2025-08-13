import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python import schema_run_python_file
from functions.write_file import schema_write_file
from functions.call_function import call_function
import sys
import warnings


def main():
    print("Hello from ai-agent!")

    #Hardcoded prompt:
    system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read files content
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    
    if len(sys.argv) > 1:
        user_prompt = sys.argv[1]
    else:
        print("prompt missing")
        sys.exit(1)
    
    messages = [types.Content(role="user", parts=[types.Part(text=user_prompt)])]
    model_name ="gemini-2.0-flash-001"
    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_run_python_file,
            schema_write_file,
        ]
    )

    if len(sys.argv) > 3:
        raise ValueError("only 1 flag is permitted")
    if len(sys.argv) == 3 and sys.argv[2] != "--verbose":
        raise ValueError("unknown flag attribute")
    verbose = len(sys.argv) == 3 and sys.argv[2] == "--verbose"


    count = 0
    while count < 20:
        try:

            response = client.models.generate_content(
                model=model_name,
                contents=messages,
                config=types.GenerateContentConfig(
                    tools=[available_functions], system_instruction=system_prompt
                )
            )
            for candidate in response.candidates:
                messages.append(candidate.content)

            if response.text and not response.function_calls:
                print(response.text)
                break

            for function_call in response.function_calls:
                function_call_result = call_function(function_call, verbose)
                if function_call_result is None:
                    print(f"DEBUG: call_function return None for {function_call.name}")
                    break
                if not hasattr(function_call_result.parts[0], 'function_response'):
                    raise Exception("Fatal Error: Invalid function response structure")
                elif verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
                messages.append(function_call_result)
    
        except Exception as e:
            print(f"Error on turn {count}: {e}")
            break
        
        count += 1

    
    if verbose:
        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")


if __name__ == "__main__":
    main()
