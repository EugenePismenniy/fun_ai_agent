import os
import subprocess
from functions.configs import DEFAULT_WORKING_DIRECTORY

def run_python_file(file_path, args=[]):

    working_directory = DEFAULT_WORKING_DIRECTORY

    working_directory_abspath = os.path.abspath(working_directory)
    file_abspath = os.path.abspath(os.path.join(working_directory, file_path))

    if not file_abspath.startswith(working_directory_abspath):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not file_abspath.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'

    if not os.path.exists(file_abspath):
        return f'Error: File "{file_path}" not found.'

    final_args = ["python", file_abspath] + args

    try:
        completed_process = subprocess.run(args=final_args, 
                                        timeout=30, 
                                        cwd=working_directory_abspath, 
                                        capture_output=True,
                                        text=True
                                        )
    except Exception as e:
        return f"Error: executing Python file: {e}"


    result_outputs = []

    if completed_process.stdout is not None and completed_process.stdout != "":
        result_outputs.append(f"STDOUT: {completed_process.stdout.rstrip("\n")}")

    if completed_process.stderr is not None and completed_process.stderr != "":
        result_outputs.append(f"STDERR: {completed_process.stderr.rstrip("\n")}")

    if completed_process.returncode != 0:
        result_outputs.append(f"Process exited with code {completed_process.returncode}") 

    if len(result_outputs) == 0:
        return "No output produced."

    return "\n".join(result_outputs)

