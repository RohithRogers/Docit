# Overview

The `src/docit/state.py` module manages the internal state, configuration, and file tracking for the `docit` project. It handles the initialization of the `.docit` directory, reading/writing configuration files, and managing ignore patterns to identify which files should be tracked for documentation.

# Functions

* **`get_docit_path() -> Path`**: Returns the `Path` object for the local `.docit` directory.
* **`get_project_config_path() -> Path`**: Returns the `Path` to the `config.json` file inside the `.docit` directory.
* **`get_global_config_path() -> Path`**: Returns the `Path` to the global `.docitconfig` file in the user's home directory.
* **`get_ignore_path() -> Path`**: Returns the `Path` to the `.docitignore` file in the current working directory.
* **`init_project() -> None`**: Initializes the workspace by creating the `.docit` directory, a default `config.json`, and a `.docitignore` file if they do not exist.
* **`is_initialized() -> bool`**: Returns `True` if the `.docit` directory and project config exist, `False` otherwise.
* **`get_global_config() -> Dict`**: Reads and returns the global configuration dictionary from the home directory. Returns an empty dict if the file is missing or invalid.
* **`set_global_config(key: str, value: str) -> None`**: Updates a specific key-value pair in the global configuration file.
* **`get_project_config() -> Dict`**: Loads the current project's configuration dictionary. Raises an `Exception` if the project is not initialized.
* **`save_project_config(config: Dict) -> None`**: Saves the provided configuration dictionary to the project's `config.json`.
* **`get_ignore_spec() -> pathspec.PathSpec`**: Loads the `.docitignore` file and returns a `PathSpec` object to filter file paths.
* **`add_path_to_tracked(path_str: str) -> List[str]`**: Adds a specified file or directory path to the project's tracked files list, ensuring that ignored files are excluded. Returns a list of the newly added paths.

# Classes

This module does not define any classes; it relies on functional programming patterns to manage configuration state and file system operations.