import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    working_dir_abs = os.path.abspath(working_directory)
    dir_joined = os.path.normpath(os.path.join(working_dir_abs, file_path))

    if os.path.commonpath([working_dir_abs, dir_joined]) != working_dir_abs:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(dir_joined):
            return f'Error: "{file_path}" does not exist or is not a regular file'
    if not dir_joined.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'
    
    try:
        command = ["python", dir_joined]
        if args is not None:
            command.extend(args)
        result = subprocess.run(
            command,
            cwd=working_dir_abs,
            text=True,
            timeout=30,
            capture_output=True
        )
        output_parts = []
        if result.stdout:
            output_parts.append(f"STDOUT: {result.stdout}")
        if result.stderr:
            output_parts.append(f"STDERR: {result.stderr}")

        if result.returncode != 0:
             output_parts.append(f"Process exited with code {result.returncode}")
        if not result.stdout and not result.stderr:
             output_parts.append("No output produced")
        return "\n".join(output_parts)
    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file within the working directory with optional arguments",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute",
            ),
                        "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional list of arguments to pass to the Python file",
            ),
        },
        required=["file_path"],
    ),
)