import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)



def get_files_info(working_directory, directory="."):
    full_path = os.path.join(working_directory, directory)
    if not os.path.abspath(full_path).startswith(os.path.abspath(working_directory)):
        return(f"Error: Cannot list '{directory}' as it is outside the permitted working directory")
    elif not os.path.isdir(full_path):
        return(f"Error: '{directory}' is not a directory")
    
    try:
        content = os.listdir(full_path)
        str_list = []
        
        for item in content:
            is_directory = os.path.isdir(os.path.join(full_path, item))
            file_size = os.path.getsize(os.path.join(full_path, item))
            str_list.append((f"- {item}: file_size={file_size} bytes, is_dir={is_directory}"))
        return "\n".join(str_list)
    except Exception as e:
        return (f"Error: {e}")
    
    