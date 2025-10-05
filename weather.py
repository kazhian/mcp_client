from mcp.server.fastmcp import FastMCP
import random
from datetime import datetime
from typing import Dict, Literal

mcp = FastMCP("WeatherAPI")

@mcp.tool("weather_tool", description="Get the current weather for a given location.")
def get_weather(location: str) -> str:
    """
    Get the current weather for a given location.
    Args:
        location (str): The location to get the weather for.
    Returns:
        str: A string describing the current weather.
    """

    if location.lower() == "nowhere":
        raise ValueError("Location 'nowhere' is not a valid location.")

    conditions = ["sunny", "cloudy", "rainy", "windy", "snowy"]
    condition1 = random.choice(conditions)
    condition2 = random.choice(conditions)

    if condition1 == condition2:
        condition = condition1
    else:
        condition = f"{condition1} and {condition2}"

    return f"The current weather in {location} is {condition}"

if __name__ == "__main__":
    mcp.run()
