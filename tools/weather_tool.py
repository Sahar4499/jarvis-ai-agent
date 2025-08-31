# tools/weather_tool.py

import requests

def get_weather(city: str) -> str:
    try:
        url = f"https://wttr.in/{city}?format=3"
        response = requests.get(url)
        if response.status_code == 200:
            return f"🌤 Weather in {city.title()}: {response.text.strip()}"
        return f"❌ Failed to get weather info for {city}"
    except Exception as e:
        return f"❌ Error fetching weather: {str(e)}"