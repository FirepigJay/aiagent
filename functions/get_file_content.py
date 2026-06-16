

import os
from config import character_limit

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        # Will be True or False
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        if not valid_target_file:
            print(f'Error: Cannot access "{file_path}" as it is outside the permitted working directory')
            return f'Error: Cannot access "{file_path}" as it is outside the permitted working directory'
        if os.path.isfile(target_file):
            with open(target_file, 'r') as f:
                content = f.read(character_limit)
                # After reading the first MAX_CHARS...
                if f.read(1):
                    content += f'[...File "{file_path}" truncated at {character_limit} characters]'
                print(f'Content of "{file_path}":\n{content}')
                return content
        else:
            print(f'Error: "{file_path}" is not a file')
            return f'Error: "{file_path}" is not a file'
    except Exception as e:
        print(f'Error: An unexpected error occurred while checking "{file_path}": {str(e)}')
        return f'Error: An unexpected error occurred while checking "{file_path}": {str(e)}'