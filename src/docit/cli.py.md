# Overview

`src/docit/cli.py` serves as the Command Line Interface (CLI) for **DocIt**, an auto-documenter for codebases. It leverages the `typer` library to provide a git-like interface, allowing users to initialize repositories, track files, monitor documentation status, and automatically generate documentation using Gemini AI models.

# Functions

### init()
Initializes a new `.docit` directory in the current working directory to track documentation state.

### config(set_key: str, value: str)
Manages global configuration keys. 
* **Arguments**:
    * `set_key`: Optional; key to set (e.g., 'api_key').
    * `value`: Optional; value associated with the key.
* **Returns**: None. Displays a table of current configurations if no arguments are provided.

### add(path: str)
Registers a file or directory to be monitored by the documentation tracker.
* **Arguments**: 
    * `path`: Required; system path to target.
* **Returns**: None. Outputs status of added files.

### status()
Displays the documentation status (up-to-date, out-of-date, or un-documented) for all tracked files.
* **Returns**: None.

### gen(path: Optional[str])
Triggers the documentation generation process for tracked files.
* **Arguments**: 
    * `path`: Optional; specific file or directory to process.
* **Returns**: None.

### check()
Verifies if all tracked files have up-to-date documentation. Designed for use in CI/CD pipelines.
* **Returns**: None. Raises `typer.Exit(1)` if any file is not up-to-date.

### models()
Lists all available Gemini models fetched from the configured API.
* **Returns**: None.

### set_model(model_name: str)
Updates the global configuration to use a specific Gemini model for documentation generation.
* **Arguments**: 
    * `model_name`: Required; the name of the model to configure.
* **Returns**: None.

# Classes

### app (typer.Typer)
The primary CLI application object. It acts as the entry point for all command decorators and manages the help documentation and command routing.

### console (rich.console.Console)
A shared instance used for formatting and printing output to the terminal with support for color and tables.