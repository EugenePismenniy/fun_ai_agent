import os
from functions.configs import DEFAULT_WORKING_DIRECTORY

def write_file(file_path, content):

    working_directory = DEFAULT_WORKING_DIRECTORY

    try:
        working_directory_abspath = os.path.abspath(working_directory)
        file_abspath = os.path.abspath(os.path.join(working_directory, file_path))

        if not file_abspath.startswith(working_directory_abspath):
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if not os.path.exists(file_abspath):
            os.makedirs(name=os.path.dirname(file_abspath), exist_ok=True)

        with open(file_abspath, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    
    except Exception as e:
        return f"Error: {e}"