from config import MAX_CHARS
from google.genai import types
import os

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets the content of the specified file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to get the content of, relative to the working directory."
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):
    try:
        working_directory_path = os.path.abspath(working_directory)
        full_file_path = os.path.abspath(os.path.join(working_directory_path, file_path))

        if not full_file_path.startswith(working_directory_path):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(full_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        MAX_CHARS = 10000

        with open(full_file_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)

            if f.read(1) != "":
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

        return file_content_string

    except Exception as e:
        return f"Error: {e}"
