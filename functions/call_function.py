
from google.genai import types
from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.run_python_file import run_python_file
from functions.write_file import write_file

def call_function(function_call_part, verbose=False):

    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")

    function_name = function_call_part.name
    function_result = None

    if function_name == "get_file_content":
        function_result = get_file_content(**function_call_part.args)
    elif function_name == 'get_files_info':
        function_result = get_files_info(**function_call_part.args)
    elif function_name == 'run_python_file':
        function_result = run_python_file(**function_call_part.args)
    elif function_name == 'write_file':
        function_result = write_file(**function_call_part.args)

    if function_result is None:
        return types.Content(
                    role="tool",
                    parts=[
                        types.Part.from_function_response(
                            name=function_name,
                            response={"error": f"Unknown function: {function_name}"},
                        )
                    ],
                )
    
    return types.Content(
                role="tool",
                parts=[
                    types.Part.from_function_response(
                        name=function_name,
                        response={"result": function_result},
                    )
                ],
            )