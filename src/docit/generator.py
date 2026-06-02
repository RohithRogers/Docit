import os
from pathlib import Path
from docit import state, tracker, parser, llm

DOCS_DIR = Path("docs")

def get_doc_path_for_file(filepath: str) -> Path:
    """Returns the corresponding documentation path in the docs/ folder."""
    original_path = Path(filepath)
    # E.g. src/docit/cli.py -> docs/src/docit/cli.md
    doc_path = DOCS_DIR / original_path.with_suffix('.md')
    return doc_path

def generate_docs(target_path: str = None) -> list:
    """
    Generates documentation for tracked files that are out-of-date or un-documented.
    If target_path is specified, only that file/folder is processed.
    Returns a list of files that were successfully documented.
    """
    tracked = tracker.update_status()
    processed_files = []
    
    # Ensure docs directory exists
    if not DOCS_DIR.exists():
        DOCS_DIR.mkdir()

    for file, info in tracked.items():
        status = info.get("status")
        
        # Filter by target_path if provided
        if target_path and not file.startswith(target_path):
            continue
            
        if status in ["un-documented", "out-of-date"]:
            content = parser.read_file_content(file)
            if not content:
                print(f"Skipping {file}: Could not read content.")
                continue
                
            try:
                doc_content = llm.generate_documentation(file, content)
                
                doc_path = get_doc_path_for_file(file)
                doc_path.parent.mkdir(parents=True, exist_ok=True)
                
                with open(doc_path, 'w', encoding='utf-8') as f:
                    f.write(doc_content)
                    
                tracker.mark_documented(file)
                processed_files.append(file)
                
            except Exception as e:
                print(f"Failed to generate docs for {file}")
                
    return processed_files
