# tools/file_tool.py

def read_file(file_path: str) -> str:
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
        return f"📄 File content from {file_path}:\n\n{content}"
    except FileNotFoundError:
        return f"❌ File '{file_path}' not found."
    except Exception as e:
        return f"❌ Error reading file: {str(e)}"