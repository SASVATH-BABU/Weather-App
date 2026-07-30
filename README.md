# 🌦 Weather App

A simple Python Weather App that fetches **live weather information** using the **WeatherAPI**. Users can search for any city in the world and view detailed weather information in the terminal.

---

## ✨ Features

- 🌍 Search weather for any city
- 🌡 Current temperature
- 🌡 Feels like temperature
- ☁ Weather condition
- 💧 Humidity
- 🌬 Wind speed
- 🧭 Wind direction
- 📈 Pressure
- 👀 Visibility
- ☀ UV Index
- ☁ Cloud cover
- 🌫 Air Quality
- 🌅 Sunrise & Sunset
- 🌙 Moonrise & Moonset
- 🌕 Moon Phase
- ❌ Handles invalid city names
- 🔁 Search multiple cities without restarting
- 🚪 Type `exit` to quit

---

## 🛠 Technologies Used

- Python 3
- Requests Library
- WeatherAPI

---

## 📦 Installation

1. Clone this repository

```bash
git clone https://github.com/your-username/weather-app.git
```

2. Install the required library

```bash
pip install requests
```

3. Get a free API key from WeatherAPI.

4. Open `main.py` and replace:

```python
API_KEY = "YOUR_WEATHERAPI_KEY"
```

with your own API key.

5. Run the program

```bash
python main.py
```

---

## 📸 Example Output

```
=======================================================
              🌦 WEATHER REPORT 🌦
=======================================================
📍 City          : Chennai
🌍 Country       : India
🕒 Local Time    : 2026-07-27 21:10

----------- Current Weather -----------
🌡 Temperature   : 29.7 °C
🌡 Feels Like    : 35.1 °C
☁ Condition     : Partly Cloudy
💧 Humidity      : 73 %
🌬 Wind Speed    : 28.1 km/h
🧭 Wind Direction: SW
📈 Pressure      : 1004 mb
👀 Visibility    : 10 km
☀ UV Index      : 1.2
☁ Cloud Cover   : 50 %

----------- Air Quality -----------
CO              : 213.5
NO₂             : 8.2
O₃              : 45.6
PM2.5           : 12.8
PM10            : 18.4

----------- Sun & Moon -----------
🌅 Sunrise      : 05:58 AM
🌇 Sunset       : 06:37 PM
🌙 Moonrise     : 09:10 AM
🌙 Moonset      : 09:03 PM
🌕 Moon Phase   : Waxing Crescent
=======================================================
```

---

## 📂 Project Structure

```
Weather-App/
│
├── main.py
├── README.md
└── requirements.txt
```

---

## 👨‍💻 Author

**Sasvath Babu**

---

## ⭐ Future Improvements

- 5-day weather forecast
- Graphical User Interface (GUI)
- Weather icons
- Save search history
- Favorite cities
- Dark mode interface

---

If you like this project, consider giving it a ⭐ on GitHub!