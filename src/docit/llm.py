from google import genai
import os
from docit import state

def get_genai_client():
    # Try getting from environment variables first (common for dev)
    api_key = os.environ.get("GOOGLE_API_KEY") or os.environ.get("GEMINI_API_KEY")
    
    # Fallback to docit config
    if not api_key:
        config = state.get_global_config()
        api_key = config.get("api_key")
        
    if not api_key:
        raise ValueError("API Key not found. Please set it using 'docit config --set api_key <YOUR_KEY>' or the GOOGLE_API_KEY environment variable.")
    
    client = genai.Client(api_key=api_key)
    return client

def generate_documentation(filepath: str, content: str) -> str:
    """Calls Gemini API to generate documentation for the given file content."""
    client = get_genai_client()
    
    prompt = f"""You are a technical documenter. Your task is to write high-quality markdown documentation for the following file: `{filepath}`. 

Read the contents below and generate structured markdown documentation explaining:
1. The overall purpose of the file.
2. Main components (classes, functions), their arguments and return types.
3. Brief usage examples if applicable.

Do NOT put ```markdown blocks around your output, just return the raw markdown text.

For the documentation, use the following format:
1. Overview
2. Functions (mainly its arguments, return types and a brief description)
3. Classes (mainly its attributes, methods, and a brief description)
4. No need any usage examples.

Make the documentation as small and clear as possible, while still being informative.

File Content ({filepath}):
```
{content}
```
"""
    
    # Use the new SDK's call structure
    response = client.models.generate_content(
        model=state.get_global_config().get("gemini_model"),
        contents=prompt
    )

    with open(f"{filepath}.md","w") as f:
        f.write(response.text)
    return response.text

