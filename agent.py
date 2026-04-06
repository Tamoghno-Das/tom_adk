from google.adk.agents.llm_agent import Agent

from zoneinfo import ZoneInfo
from datetime import datetime

def get_current_time(city: str) -> dict:
    """Returns the current time in a specified city."""
    # Simple mapping or logic to find timezone for the city
    if city.lower() == "newyork":
        tz_identifier = "America/New_York"
    # ... logic for other cities ...
    tz = ZoneInfo(tz_identifier)
    now = datetime.now(tz)
    return {"status": "success", "time": now.strftime("%I:%M %p")}


def calc(a:int,b:int)->int:
    return a+b



root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description="Tells the current time in a specified city.",
    instruction="You are a helpful assistant that tells the current time in cities. Use the 'get_current_time' tool for this purpose.",
    tools=[get_current_time],
)