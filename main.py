import random
from fastmcp import FastMCP
from app.tools.calendar_tool import create_event
from app.tools.docs_tool import create_documentation
from app.tools.email_tool import send_email

mcp = FastMCP(name="MCP Session")

mcp.add_tool(create_event)
mcp.add_tool(create_documentation)
mcp.add_tool(send_email)

if __name__ == "__main__":
    mcp.run(transport="streamable-http", host="0.0.0.0", port=8000)