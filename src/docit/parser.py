from pathlib import Path
from typing import Optional

def read_file_content(filepath: str) -> Optional[str]:
    """
    Reads the content of a file.
    In the future, this can be expanded to use AST parsing to extract
    specific classes or functions to document them individually.
    """
    path = Path(filepath)
    if not path.exists() or not path.is_file():
        return None
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception:
        return None
