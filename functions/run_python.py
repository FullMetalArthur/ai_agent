import subprocess
import os
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file immediately. Use empty args array [] if no arguments needed.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The Python file being run, relative to the working directory"
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="an optional list of arguments to pass to the Python file being run"
            ),
        },
        required=["file_path"]
    ),
)

def run_python_file(working_directory, file_path, args=None):
    if args is None:
        args = []

    print(f"DEBUG: working_directory = {working_directory}")
    print(f"DEBUG: file_path = {file_path}")
    print(f"DEBUG: args = {args}")

    full_path = os.path.join(working_directory, file_path)
    print(f"DEBUG: full_path = {full_path}")
    print(f"DEBUG: file exists? {os.path.isfile(full_path)}")
    if not os.path.abspath(full_path).startswith(os.path.abspath(working_directory)):
        return(f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')
    
    if not os.path.isfile(full_path):
        return(f'Error: File "{file_path}" not found.')
    elif not os.path.abspath(full_path).endswith(".py"):
        return(f'Error: "{file_path}" is not a Python file.')
    
    command = ["python", file_path] + args
    print(f"DEBUG: command = {command}")

    try:
        completed = subprocess.run(
            command,
            capture_output=True,
            text=True,
            cwd=working_directory,
            timeout=30
        )
        
        print(f"DEBUG: returncode = {completed.returncode}")
        print(f"DEBUG: stdout = '{completed.stdout}'")
        print(f"DEBUG: stderr = '{completed.stderr}'")
        if not completed.stdout and not completed.stderr:
            return 'No output produced.'
        
        output_str = f'STDOUT: {completed.stdout} STDERR: {completed.stderr}'
        if completed.returncode != 0:
            return f'{output_str} Process exited with code {completed.returncode}'
        
        return output_str
        
    except Exception as e:
        return f'Error: executing python file: {e}'
    