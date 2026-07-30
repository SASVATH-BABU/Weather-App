import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("WEATHER_API_KEY")

while True:

    city = input("\nEnter city name (or type 'exit' to quit): ").strip()

    if city.lower() == "exit":
        print("\n👋 Thanks for using the Weather App!")
        break

    url = f"https://api.weatherapi.com/v1/forecast.json?key={API_KEY}&q={city}&days=1&aqi=yes&alerts=no"

    response = requests.get(url)
    data = response.json()

    if "error" in data:
        print("\n❌", data["error"]["message"])
        continue

    location = data["location"]
    current = data["current"]
    forecast = data["forecast"]["forecastday"][0]
    astro = forecast["astro"]

    print("\n" + "=" * 55)
    print("              🌦 WEATHER REPORT 🌦")
    print("=" * 55)

    print(f"📍 City          : {location['name']}")
    print(f"🌍 Country       : {location['country']}")
    print(f"🕒 Local Time    : {location['localtime']}")

    print("\n----------- Current Weather -----------")
    print(f"🌡 Temperature   : {current['temp_c']} °C")
    print(f"🌡️ Feels Like   : {current['feelslike_c']} °C")
    print(f"☁ Condition     : {current['condition']['text']}")
    print(f"💧 Humidity      : {current['humidity']} %")
    print(f"🌬 Wind Speed    : {current['wind_kph']} km/h")
    print(f"🧭 Wind Direction: {current['wind_dir']}")
    print(f"📈 Pressure      : {current['pressure_mb']} mb")
    print(f"👀 Visibility    : {current['vis_km']} km")
    print(f"☀ UV Index      : {current['uv']}")
    print(f"☁ Cloud Cover   : {current['cloud']} %")

    print("\n----------- Air Quality -----------")
    air = current.get("air_quality", {})
    print(f"CO              : {air.get('co', 'N/A')}")
    print(f"NO₂             : {air.get('no2', 'N/A')}")
    print(f"O₃              : {air.get('o3', 'N/A')}")
    print(f"PM2.5           : {air.get('pm2_5', 'N/A')}")
    print(f"PM10            : {air.get('pm10', 'N/A')}")

    print("\n----------- Sun & Moon -----------")
    print(f"🌅 Sunrise      : {astro['sunrise']}")
    print(f"🌇 Sunset       : {astro['sunset']}")
    print(f"🌙 Moonrise     : {astro['moonrise']}")
    print(f"🌙 Moonset      : {astro['moonset']}")
    print(f"🌕 Moon Phase   : {astro['moon_phase']}")

    print("=" * 55)