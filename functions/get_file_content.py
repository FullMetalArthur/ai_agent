from config import MAX_CHARS
from google.genai import types
import os

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the content of the file truncated at 10000 characters, constrained to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file being read for its content, relative to the working directory",
            ),
        },
        required=["file_path"]
    ),
)


def get_file_content(working_directory, file_path):
    full_path = os.path.join(working_directory, file_path)
    if not os.path.abspath(full_path).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    elif not os.path.isfile(full_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'  
    
    try:
        with open(full_path, "r") as f:    
            content = f.read(MAX_CHARS + 1)

            if len(content) > MAX_CHARS:
                message = f'[...File "{file_path}" truncated at 10000 characters]'
                content += content[:MAX_CHARS] + message
                return content

            return content

    except Exception as e:
        return (f"Error: {e}")