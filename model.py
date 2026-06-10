import os
import requests
from dotenv import load_dotenv
from pydantic import BaseModel
from pydantic_ai import Agent, RunContext
from pydantic_ai.settings import ModelSettings

# Load environment variables
load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")

# Weather Forecast Schema
class WeatherForecast(BaseModel):
    location: str
    description: str
    temperature_celsius: float

# Weather Agent
weather_agent = Agent(
    model="groq:llama-3.1-8b-instant",
    model_settings=ModelSettings(temperature=0.2),
    output_type=str,
    system_prompt=("You are a helpful weather assistant. Use the 'get_weather_forecast' tool "
                   "to find current weather conditions for any city. Provide clean and friendly answers.")
)

# Weather Tool
@weather_agent.tool
def get_weather_forecast(ctx: RunContext, city: str) -> WeatherForecast:
    """
    Returns current weather forecast for a city using OpenWeatherMap API.
    """
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        'q': city,
        'appid': API_KEY,
        'units': 'metric'
    }

    res = requests.get(url, params=params).json()

    return WeatherForecast(
        location=res.get("name", city),
        description=res.get("weather", [{}])[0].get("description", "No data").capitalize(),
        temperature_celsius=res.get("main", {}).get("temp", 0.0)
    )
