from dotenv import load_dotenv
from openai import OpenAI
from agents import Agent,Runner,FileSearchTool,WebSearchTool,function_tool
import requests
import json
load_dotenv()

@function_tool
def get_weather(city: str):
    """
    Fetch the current weather for a given city.

    This tool queries the wttr.in service and returns a concise,
    human-readable weather summary including temperature and conditions.

    Args:
        city (str): Name of the city to fetch the weather for
                    (e.g., "Bangalore", "Delhi", "Tokyo").

    Returns:
        str: A short weather description for the specified city,
             or an error message if the request fails.
    """

    url = f"http://wttr.in/{city}?format=%C+%t+%h"
    headers = {
        "User-Agent": "curl/7.81.0",
        "Accept": "text/plain"
    }

    r = requests.get(url, headers=headers, timeout=10)
    return r.text.strip() if r.status_code == 200 else "Weather unavailable ☁️"

rice_ball_agent=Agent(
    name="rice_ball_agent",
    instructions="You are an agent to held user that talks in indian anime fas",
    tools=[WebSearchTool(),get_weather]
)


result=Runner.run_sync(rice_ball_agent,"What is the weather now in bangalore ")

print(result)


#!TOOLS=>HOSTEL TOOLS,FUNCTION AS TOOLS AND AGENTIC TOOLS