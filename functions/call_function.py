from google.genai import types
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python import run_python_file

def call_function(function_call_part, verbose=False):
    
    function_map = {
        "get_file_content":get_file_content,
        "get_files_info":get_files_info,
        "write_file":write_file,
        "run_python_file":run_python_file
    }
    function_name = function_call_part.name
    
    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")
    
    
    if function_map.get(function_name) == None:  
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )
    else:
        actual_function = function_map[function_name]
        args = function_call_part.args
        args["working_directory"] = "./calculator"
#       print(f"DEBUG: Calling {function_name} with args: {args}")
        result = actual_function(**args)
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"result": result},
                )
            ],
        )

