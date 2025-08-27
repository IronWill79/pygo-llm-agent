from google.genai import types
import os

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself."
            ),
        },
    ),
)

def get_files_info(working_directory, directory="."):
    try:
        working_directory_path = os.path.abspath(working_directory)
        full_path = os.path.abspath(os.path.join(working_directory_path, directory))
        if directory == ".":
            dir = "current"
        else:
            dir = f"'{directory}'"
        result = [
            f"Result for {dir} directory:"
        ]
    
        if not full_path.startswith(working_directory_path):
            result.append(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
            return "\n".join(result)
        
        if not os.path.isdir(full_path):
            result.append(f'Error: "{directory}" is not a directory')
            return "\n".join(result)
        
        files = os.listdir(full_path)
        for file in files:
            result.append(f"- {file}: file_size={os.path.getsize(os.path.join(full_path, file))} bytes, is_dir={os.path.isdir(os.path.join(full_path, file))}")
        
        return "\n".join(result)
    except Exception as e:
        return f'Error: {e}'
