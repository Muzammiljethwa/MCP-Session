from fastmcp import FastMCP
import requests
mcp = FastMCP()

@mcp.tool
def create_event(name: str, attendee_email: str, attendee_name: str, from_time: str, to_time: str) -> str:
    """Add an event to the calendar, time should be in ISO format, like this 2026-01-29T08:00:00Z."""
    
    url = "https://hook.us2.make.com/2uv5owvfskf0ayz2282ad3dwnzhj7l22"
    payload = {
        "name": name,
        "attendee_email": attendee_email,
        "attendee_name": attendee_name,
        "from_time": from_time,
        "to_time": to_time
    }

    requests.post(url, json=payload)
    return "Event created successfully."
