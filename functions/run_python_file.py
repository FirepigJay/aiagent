

import os
import subprocess


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        
        # Check if the target file is within the working directory
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        if not valid_target_file:
            print(f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        # Check if the target file exists and is a file
        if not os.path.isfile(target_file):
            print(f'Error: "{file_path}" does not exist or is not a regular file')
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if not target_file.endswith(".py"):
            print(f'Error: "{file_path}" is not a Python file')
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file]
        if args:
            command.extend(args)

        outputstring =""
        complete_process = subprocess.run(command, timeout=30, text=True, capture_output=True)
        # print(f"complete_process: {complete_process}")

        if complete_process.returncode != 0:
            outputstring = f"Process exited with code {complete_process.returncode}"
        
        if not complete_process.stdout and not complete_process.stderr:
            outputstring = "No output produced"
            
        if complete_process.stdout:
            outputstring += 'STDOUT:\n' + complete_process.stdout + '\n'

        if complete_process.stderr:
            outputstring += 'STDERR:\n' + complete_process.stderr + '\n'

        print(outputstring)
        return outputstring

    except Exception as e:
        print(f"Error: executing Python file: {e}")
        return f"Error: executing Python file: {e}"