import typer
from rich.console import Console
from rich.table import Table
from typing import Optional
from docit import state, tracker

app = typer.Typer(help="DocIt: A git-like auto-documenter for your codebase.")
console = Console()

@app.command()
def init():
    """Initialize a new docit project in the current directory."""
    if state.is_initialized():
        console.print("[yellow]Project is already initialized.[/yellow]")
        return
    
    state.init_project()
    console.print("[green]Initialized empty DocIt repository in .docit/[/green]")
    console.print("Created default [bold].docitignore[/bold]")

@app.command()
def config(
    set_key: str = typer.Option(None, "--set", help="Set a global configuration key (e.g. 'api_key')."),
    value: str = typer.Argument(None, help="The value to set if --set is used.")
):
    """Manage global configuration (e.g., API keys)."""
    if set_key:
        if not value:
            console.print("[red]Error: Value must be provided when using --set.[/red]")
            raise typer.Exit(1)
        state.set_global_config(set_key, value)
        console.print(f"[green]Successfully set '{set_key}' globally.[/green]")
    else:
        # Just print current config
        conf = state.get_global_config()
        if not conf:
            console.print("No global configurations set.")
            return
        table = Table("Key", "Value")
        for k, v in conf.items():
            # partially mask api keys
            if "key" in k.lower() and len(v) > 8:
                display_v = f"{v[:4]}...{v[-4:]}"
            else:
                display_v = v
            table.add_row(k, display_v)
        console.print(table)

@app.command()
def add(path: str = typer.Argument(..., help="Path to file or directory to track.")):
    """Add file contents to the documentation tracker."""
    if not state.is_initialized():
        console.print("[red]Error: Not a DocIt repository (or any of the parent directories).[/red]")
        raise typer.Exit(1)
    
    try:
        added_files = state.add_path_to_tracked(path)
        if added_files:
            for f in added_files:
                console.print(f"Added [green]{f}[/green]")
        else:
            console.print(f"No new files added. (Maybe ignored by .docitignore?)")
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")

@app.command()
def status():
    """Show the documentation status of tracked files."""
    if not state.is_initialized():
        console.print("[red]Error: Not a DocIt repository.[/red]")
        raise typer.Exit(1)
    
    tracked = tracker.update_status()
    
    if not tracked:
        console.print("No files tracked. Use [bold]docit add <path>[/bold] to start tracking.")
        return
        
    table = Table("File", "Documentation Status")
    for file, info in tracked.items():
        status_text = info.get("status", "unknown")
        
        if status_text == "un-documented":
            color = "red"
        elif status_text == "out-of-date":
            color = "yellow"
        elif status_text == "up-to-date":
            color = "green"
        else:
            color = "white"
            
        table.add_row(file, f"[{color}]{status_text}[/{color}]")
        
    console.print(table)

@app.command()
def gen(path: Optional[str] = typer.Argument(None, help="Path to file or directory to generate docs for.")):
    """Generate documentation for tracked files."""
    if not state.is_initialized():
        console.print("[red]Error: Not a DocIt repository.[/red]")
        raise typer.Exit(1)
        
    console.print("[cyan]Analyzing tracked files and generating documentation...[/cyan]")
    
    from docit import generator
    processed = generator.generate_docs(path)
    
    if processed:
        for f in processed:
            console.print(f"[green]Successfully generated docs for {f}[/green]")
    else:
        console.print("No documentation generated. All files might be up-to-date or ignored.")

@app.command()
def check():
    """Verify documentation coverage (useful for CI/CD)."""
    if not state.is_initialized():
        console.print("[red]Error: Not a DocIt repository.[/red]")
        raise typer.Exit(1)
        
    tracked = tracker.update_status()
    issues = False
    
    for file, info in tracked.items():
        status = info.get("status")
        if status != "up-to-date":
            issues = True
            console.print(f"[red]Failed:[/red] {file} is {status}")
            
    if issues:
        console.print("[red]Documentation check failed. Please run 'docit gen' to update docs.[/red]")
        raise typer.Exit(1)
        
    console.print("[green]Documentation check passed! 100% coverage.[/green]")

@app.command()
def models():
    """List available Gemini models."""
    from docit import llm
    try:
        client = llm.get_genai_client()
        models = client.models.list()
        table = Table("Model Name", "Description")
        for m in models:
            table.add_row(m.name, m.description or "No description")
        console.print(table)
    except Exception as e:
        console.print(f"[red]Error fetching models: {e}[/red]")

@app.command()
def set_model(model_name: str = typer.Argument(..., help="Name of the Gemini model to use for documentation generation.")):
    """Set the Gemini model to use for documentation generation."""
    from docit import llm
    try:
        client = llm.get_genai_client()
        available_models = [m.name for m in client.models.list()]
        # Clear the models/ prefix if user included it
        for models in available_models:
            if models.startswith("models/"):
                available_models.append(models[len("models/"):])
                available_models.remove(models)
        
        if model_name not in available_models:
            console.print(f"[red]Model '{model_name}' not found. Available models:[/red]")
            for m in available_models:
                console.print(f"- {m}")
            raise typer.Exit(1)
        
        state.set_global_config("gemini_model", model_name)
        console.print(f"[green]Successfully set Gemini model to '{model_name}'.[/green]")
    except Exception as e:
        console.print(f"[red]Error setting model: {e}[/red]")

if __name__ == "__main__":
    app()
