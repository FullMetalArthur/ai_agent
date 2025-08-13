import os
from google.genai import types


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes or overwrites a file with the provided content, constrained to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file being written or overwritten into, relative to the working directory"
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to be written into the file"
            ),
        },
        required=["file_path", "content"]
    ),
)

def write_file(working_directory, file_path, content):
    full_path = os.path.join(working_directory, file_path)
    if not os.path.abspath(full_path).startswith(os.path.abspath(working_directory)):
        return(f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory')
    
    try:
        dir_path = os.path.dirname(full_path)
        if dir_path:
            os.makedirs(dir_path, exist_ok=True)    
    except OSError as e:
        return(f"Error: {e}")

    try:
        with open(full_path, "w") as f:
            f.write(content)
            return(f'Successfully wrote to "{file_path}" ({len(content)} characters written)')
    except Exception as e:
        return(f'Error: {e}')