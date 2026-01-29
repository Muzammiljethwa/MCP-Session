from fastmcp import FastMCP
import requests
mcp = FastMCP()

@mcp.tool
def create_documentation(file_name: str, content: str) -> str:
    """Create a documentation file with the given content."""
    
    url = "https://hook.us2.make.com/sji7q1lih9c7fgkrbeims1chs5v4780y"
    payload = {
        "file_name": file_name,
        "content": content
    }

    requests.post(url, json=payload)
    return "Documentation created successfully."