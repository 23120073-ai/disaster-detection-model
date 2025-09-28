import requests
from config.keys import OPENWEATHER_API_KEY

def get_weather(lat, lon):
    url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={OPENWEATHER_API_KEY}"
    r = requests.get(url)
    data = r.json()

    weather_info = {
        "storm": False,
        "desc": None
    }

    if "weather" in data:
        desc = data["weather"][0]["description"]
        weather_info["desc"] = desc

        if any(x in desc.lower() for x in ["storm", "cyclone", "hurricane", "heavy rain", "flood"]):
            weather_info["storm"] = True

    return weather_info
