# DocIt

A git-like CLI tool that automatically generates and maintains markdown documentation for your codebase — powered by Google Gemini.

DocIt tracks your source files, detects when code changes, and uses AI to generate structured, up-to-date documentation so you never have to write it manually again.

---

## Features

- **Git-like workflow** — `init`, `add`, `status`, `gen`, and `check` commands that feel familiar
- **AI-powered generation** — Uses Google Gemini to produce structured markdown docs
- **Change detection** — SHA-256 hashing tracks file modifications and flags out-of-date docs
- **`.docitignore` support** — Exclude files and directories with gitignore-style patterns
- **CI/CD ready** — `docit check` returns a non-zero exit code when docs are stale
- **Configurable models** — Choose which Gemini model to use for generation

---

## Installation

### From source (development)

```bash
git clone https://github.com/RohithRogers/Docit.git
cd Docit
pip install -e .
```

### Requirements

- Python ≥ 3.9
- A [Google Gemini API key](https://aistudio.google.com/apikey)

---

## Quick Start

```bash
# 1. Initialize DocIt in your project
docit init

# 2. Configure your Gemini API key
docit config --set api_key YOUR_GEMINI_API_KEY

# 3. Set the Gemini model to use
docit set-model gemini-2.0-flash

# 4. Start tracking files
docit add src/

# 5. Check documentation status
docit status

# 6. Generate documentation
docit gen
```

Generated docs are written to the `docs/` directory, mirroring your source tree structure:

```
src/docit/cli.py  →  docs/src/docit/cli.md
src/docit/llm.py  →  docs/src/docit/llm.md
```

---

## Commands

| Command | Description |
|---------|-------------|
| `docit init` | Initialize a new DocIt project in the current directory |
| `docit add <path>` | Add a file or directory to the documentation tracker |
| `docit status` | Show documentation status of all tracked files |
| `docit gen [path]` | Generate docs for tracked files (optionally filter by path) |
| `docit check` | Verify 100% documentation coverage (useful for CI/CD) |
| `docit config` | View current global configuration |
| `docit config --set <key> <value>` | Set a global config value (e.g. `api_key`) |
| `docit models` | List available Gemini models |
| `docit set-model <model_name>` | Set which Gemini model to use for generation |

### Documentation Status

When you run `docit status`, each file is shown with one of three states:

| Status | Meaning |
|--------|---------|
| 🟢 `up-to-date` | Docs exist and the source hasn't changed since generation |
| 🟡 `out-of-date` | Source has been modified since docs were last generated |
| 🔴 `un-documented` | File is tracked but has no generated docs yet |

---

## Configuration

### API Key

DocIt needs a Google Gemini API key. You can provide it in two ways:

**Option 1 — Via DocIt config (recommended):**

```bash
docit config --set api_key YOUR_GEMINI_API_KEY
```

**Option 2 — Via environment variable:**

```bash
export GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
# or
export GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

### Model Selection

```bash
# List available models
docit models

# Set the model to use
docit set-model gemini-2.0-flash
```

Global config is stored at `~/.docitconfig`.

---

## `.docitignore`

Control which files DocIt skips by editing the `.docitignore` file in your project root. It uses the same glob pattern syntax as `.gitignore`:

```gitignore
# DocIt Ignore File
.env
.git
__pycache__
.docit
node_modules/
*.log
```

A default `.docitignore` is created automatically when you run `docit init`.

---

## CI/CD Integration

Use `docit check` in your CI pipeline to enforce documentation coverage:

```yaml
# GitHub Actions example
- name: Check documentation coverage
  run: |
    pip install -e .
    docit check
```

The command exits with code **1** if any tracked file is `un-documented` or `out-of-date`, and **0** if all docs are current.

---

## Project Structure

```
src/docit/
├── __init__.py      # Package metadata and version
├── cli.py           # Typer CLI — all commands are defined here
├── generator.py     # Orchestrates doc generation for tracked files
├── llm.py           # Google Gemini API client and prompt engineering
├── parser.py        # File content reader (extensible for AST parsing)
├── state.py         # Project & global config, .docitignore, file tracking
└── tracker.py       # SHA-256 change detection and status management
```

---

## Tech Stack

- [Typer](https://typer.tiangolo.com/) — CLI framework
- [Rich](https://rich.readthedocs.io/) — Terminal formatting and tables
- [Google GenAI SDK](https://ai.google.dev/gemini-api/docs/quickstart?lang=python) — Gemini API client
- [pathspec](https://github.com/cpburnz/python-pathspec) — Gitignore-style pattern matching

---

## Built for Developers
