def execute_code(language, code):
    import subprocess

    # Define the command based on the programming language
    commands = {
        'python': ['python', '-c', code],
        'javascript': ['node', '-e', code],
        'java': ['java', '-cp', '.', 'Main'],  # Assumes a Main class exists
        'cpp': ['g++', '-o', 'temp_program', '-x', 'c++', '-'],
        'csharp': ['csc', '-out:temp_program.exe', '-'],
        'go': ['go', 'run', '-'],
        'rust': ['rustc', '-o', 'temp_program', '-'],
        'typescript': ['ts-node', '-e', code],
    }

    if language not in commands:
        return "Unsupported language"

    try:
        # Handle special cases for languages that require file execution
        if language in ['java', 'cpp', 'csharp', 'rust']:
            # Write code to a temporary file
            with open('temp_program.' + ('java' if language == 'java' else 'cpp' if language == 'cpp' else 'exe' if language == 'csharp' else 'rs'), 'w') as f:
                f.write(code)

            # Compile if necessary
            if language in ['cpp', 'csharp', 'rust']:
                compile_command = commands[language][:-1]  # Exclude the last argument
                subprocess.run(compile_command, input=code.encode(), check=True)

            # Execute the compiled program
            result = subprocess.run(['./temp_program' if language != 'csharp' else 'temp_program.exe'], capture_output=True, text=True)
        else:
            # Execute the command directly for interpreted languages
            result = subprocess.run(commands[language], capture_output=True, text=True)

        return result.stdout if result.returncode == 0 else result.stderr

    except Exception as e:
        return str(e)