from google.genai import types

import os
from pathlib import Path


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            print(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if Path(target_dir).is_dir():
            message:str = ''
            for file in os.listdir(target_dir):
                file_name = file
                file_path = os.path.join(target_dir, file)
                file_size = os.path.getsize(file_path)
                is_dir = os.path.isdir(file_path)
                message += f'- {file_name}: file_size={file_size} bytes, is_dir={is_dir}\n'
                print(f'- {file_name}: file_size={file_size} bytes, is_dir={is_dir}')

                if is_dir:
                    get_files_info(working_directory, os.path.join(directory, file_path))
            return message
        else:
            print(f'Error: "{directory}" is not a directory')
            return f'Error: "{directory}" is not a directory'
    except Exception as e:
        print(f'Error: An unexpected error occurred while checking "{directory}": {str(e)}')
        return f'Error: An unexpected error occurred while checking "{directory}": {str(e)}'

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
