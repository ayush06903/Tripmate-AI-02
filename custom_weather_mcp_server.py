from mcp.server.fastmcp import FastMCP           #python library that is used to create mcp serevr
import requests
import os 
from dotenv import load_dotenv

load_dotenv()

mcp = FastMCP("Weather MCP Server")


OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")        #since we will create a cusot serevr and then we will create a custom function and inside that custom function we will fo this api call


@mcp.tool()     #if we put this decorator above a python function then it becomes mcp tool
def get_current_weather(city: str):          #this is just a simple function in which if we give city name then it returns weather info of that city

    response = requests.get(
        "https://api.openweathermap.org/data/2.5/weather",
                     #since ye hmara custom mcp tool hai aur in future agr open weather ne apni api me kch change kra to yha pr hmko hi api chahnge kri hogi as ourselves are owner of this custom mcp serevr
        params={
            "q": city,
            "appid": OPENWEATHER_API_KEY,
            "units": "metric"
        }
    )

    data = response.json()

    #incase api call ki http req success nhi rhi
    if response.status_code != 200:
        return data

    return {
        "city": data["name"],
        "temperature_c": data["main"]["temp"],
        "feels_like_c": data["main"]["feels_like"],
        "humidity": data["main"]["humidity"],
        "condition": data["weather"][0]["description"],
        "wind_speed": data["wind"]["speed"]
    }



@mcp.tool()
def get_forecast(city: str):

    url = (
        "https://api.openweathermap.org/data/2.5/forecast"
    )

    params = {
        "q": city,
        "appid": OPENWEATHER_API_KEY,
        "units": "metric"
    }

    response = requests.get(
        url,
        params=params
    )

    data = response.json()

    forecast = []

    # Return first 5 forecast entries
    for item in data["list"][:5]:

        forecast.append(
            {
                "datetime": item["dt_txt"],
                "temperature": item["main"]["temp"],
                "weather": item["weather"][0]["description"]
            }
        )

    return {
        "city": city,
        "forecast": forecast
    }




if __name__ == "__main__":
    mcp.run()            #so to locally run this mcp server that we have created we need to put mcp.run() here