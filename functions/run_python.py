from config import AGENT_TIMEOUT
from google.genai import types
import os
import subprocess

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the specified python file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The python file to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="The arguments for the file execution",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Each of the arguments passed in"
                ),
                nullable=True,
            ),
        },
        required=["file_path"],
    ),
)

def run_python_file(working_directory, file_path, args=[]):
    try:
        working_directory_path = os.path.abspath(working_directory)
        full_path = os.path.abspath(os.path.join(working_directory_path, file_path))
    
        if not full_path.startswith(working_directory_path):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.exists(full_path):
            return f'Error: File "{file_path}" not found.'

        if not full_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file.'

        try:
            process_result = subprocess.run(["python3", full_path, *args], capture_output=True, timeout=AGENT_TIMEOUT)
        except Exception as e:
            return f"Error: executing Python file: {e}"

            return "No output produced."

        result = []

        if not process_result.stdout:
            result.append(f"STDOUT: No output produced.")
        else:
            result.append(f"STDOUT: {process_result.stdout}")
        if process_result.stderr:
            result.append(f"STDERR: {process_result.stderr}")
        if process_result.returncode != 0:
            result.append(f"Process exited with code {process_result.returncode}")
        return "\n".join(result)

    except Exception as e:
        return f'Error: {e}'
