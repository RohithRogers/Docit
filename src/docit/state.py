import os
import json
import pathspec
from pathlib import Path
from typing import List, Dict, Optional

DOCIT_DIR = ".docit"
PROJECT_CONFIG_FILE = "config.json"
GLOBAL_CONFIG_FILE = ".docitconfig"
IGNORE_FILE = ".docitignore"

def get_docit_path() -> Path:
    return Path.cwd() / DOCIT_DIR

def get_project_config_path() -> Path:
    return get_docit_path() / PROJECT_CONFIG_FILE

def get_global_config_path() -> Path:
    return Path.home() / GLOBAL_CONFIG_FILE

def get_ignore_path() -> Path:
    return Path.cwd() / IGNORE_FILE

def init_project():
    """Initializes the .docit directory and default files."""
    docit_path = get_docit_path()
    if not docit_path.exists():
        docit_path.mkdir(parents=True)
    
    project_config = get_project_config_path()
    if not project_config.exists():
        with open(project_config, 'w') as f:
            json.dump({"tracked_files": {}, "file_hashes": {}}, f, indent=4)
            
    ignore_path = get_ignore_path()
    if not ignore_path.exists():
        with open(ignore_path, 'w') as f:
            f.write("# DocIt Ignore File\n.env\n.git\n__pycache__\n.docit\n")

def is_initialized() -> bool:
    return get_docit_path().exists() and get_project_config_path().exists()

def get_global_config() -> Dict:
    path = get_global_config_path()
    if not path.exists():
        return {}
    with open(path, 'r') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}

def set_global_config(key: str, value: str):
    config = get_global_config()
    config[key] = value
    with open(get_global_config_path(), 'w') as f:
        json.dump(config, f, indent=4)

def get_project_config() -> Dict:
    if not is_initialized():
        raise Exception("Project not initialized. Run 'docit init' first.")
    with open(get_project_config_path(), 'r') as f:
        return json.load(f)

def save_project_config(config: Dict):
    with open(get_project_config_path(), 'w') as f:
        json.dump(config, f, indent=4)

def get_ignore_spec() -> pathspec.PathSpec:
    ignore_path = get_ignore_path()
    lines = []
    if ignore_path.exists():
        with open(ignore_path, 'r') as f:
            lines = f.readlines()
    return pathspec.PathSpec.from_lines(pathspec.patterns.GitWildMatchPattern, lines)

def add_path_to_tracked(path_str: str) -> List[str]:
    """Adds a file or directory to tracked files, respecting .docitignore."""
    spec = get_ignore_spec()
    path = Path(path_str)
    added = []

    if not path.exists():
        raise FileNotFoundError(f"Path '{path_str}' does not exist.")

    config = get_project_config()
    tracked = config.get("tracked_files", {})

    files_to_check = []
    if path.is_file():
        files_to_check.append(path.absolute())
    elif path.is_dir():
        for root, dirs, files in os.walk(path):
            for file in files:
                files_to_check.append((Path(root) / file).absolute())

    cwd = Path.cwd()
    for f in files_to_check:
        try:
            rel_path = f.relative_to(cwd).as_posix()
        except ValueError:
            continue # Skip files outside the cwd
        if not spec.match_file(rel_path):
            if rel_path not in tracked:
                tracked[rel_path] = {"status": "un-documented"}
                added.append(rel_path)

    config["tracked_files"] = tracked
    save_project_config(config)
    return added
