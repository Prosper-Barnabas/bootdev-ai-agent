import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        abs_working_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_working_dir, directory))
        if os.path.commonpath([abs_working_dir, target_dir]) != abs_working_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        results = []
        try:
            target_dir_contents = os.listdir(target_dir)
        except Exception as e:
            return f"Error: {e}"
        for item in target_dir_contents:
            name = item
            try:
                size = os.path.getsize(os.path.join(target_dir, item))
            except Exception as e:
                return f"Error: {e}"
            try:
                is_dir = os.path.isdir(os.path.join(target_dir, item))
            except Exception as e:
                return f"Error: {e}"
            results.append(f"- {name}: file_size={size} bytes, is_dir={is_dir}")
        return "\n".join(results)

    except Exception as e:
        return f"Error: {e}"
