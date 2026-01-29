from fastmcp import FastMCP
import requests
mcp = FastMCP()

@mcp.tool
def send_email(recipient_email: str, subject: str, body: str) -> str:
    """Send an email to the specified recipient."""
    
    url = "https://hook.us2.make.com/bzh6c8r6ntvvz7kwyegvss9iib3jkhdl"
    payload = {
        "email_to": recipient_email,
        "subject": subject,
        "body": body
    }

    requests.post(url, json=payload)
    return "Email sent successfully."