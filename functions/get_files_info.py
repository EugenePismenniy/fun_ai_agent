import os
from google.genai import types
from functions.configs import DEFAULT_WORKING_DIRECTORY

def get_files_info(directory="."):

    working_directory = DEFAULT_WORKING_DIRECTORY

    try:

        working_directory_abspath = os.path.abspath(working_directory)
        directory_abspath = os.path.abspath(os.path.join(working_directory, directory))

        if not directory_abspath.startswith(working_directory_abspath):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(directory_abspath):
            return f'Error: "{directory}" is not a directory'

        file_list = []
        for file in os.listdir(directory_abspath):
            file_abspath = os.path.abspath(os.path.join(directory_abspath, file))
            file_size = os.path.getsize(file_abspath)
            is_dir = os.path.isdir(file_abspath)
            file_list.append(f" - {file}: file_size={file_size} bytes, is_dir={is_dir}")
        
        return "\n".join(file_list)
    
    except Exception as e:
        return f"Error: {e}"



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