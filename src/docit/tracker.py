import hashlib
from pathlib import Path
from typing import Dict
from docit import state

def get_file_hash(filepath: str) -> str:
    """Compute the SHA256 hash of a file."""
    path = Path(filepath)
    if not path.exists() or not path.is_file():
        return ""
    
    sha256_hash = hashlib.sha256()
    with open(filepath, "rb") as f:
        # Read and update hash string value in blocks of 4K
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()

def update_status() -> Dict:
    """
    Checks all tracked files against their stored hashes.
    Returns the updated tracked_files dictionary.
    """
    config = state.get_project_config()
    tracked = config.get("tracked_files", {})
    hashes = config.get("file_hashes", {})
    
    changed = False
    
    for file, info in tracked.items():
        current_status = info.get("status", "unknown")
        
        if current_status == "un-documented":
            continue
            
        current_hash = get_file_hash(file)
        stored_hash = hashes.get(file, "")
        
        if current_hash != stored_hash:
            if current_status == "up-to-date":
                # Code has changed since docs were generated
                tracked[file]["status"] = "out-of-date"
                changed = True

    if changed:
        config["tracked_files"] = tracked
        state.save_project_config(config)
        
    return tracked

def mark_documented(filepath: str):
    """
    Called when documentation is successfully generated for a file.
    Updates the status to 'up-to-date' and saves the new hash.
    """
    config = state.get_project_config()
    tracked = config.get("tracked_files", {})
    hashes = config.get("file_hashes", {})
    
    if filepath not in tracked:
        return
        
    tracked[filepath]["status"] = "up-to-date"
    hashes[filepath] = get_file_hash(filepath)
    
    config["tracked_files"] = tracked
    config["file_hashes"] = hashes
    state.save_project_config(config)

