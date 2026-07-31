# 🌦 Weather App

A simple Python Weather App that fetches **live weather information** using **WeatherAPI**. Users can search for any city in the world and view detailed weather information directly in the terminal.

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
- Requests
- Python Dotenv
- WeatherAPI

---

## 📦 Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/your-username/Weather-App.git
cd Weather-App
```

### 2. Install the required dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Create a `.env` file

Create a file named **`.env`** in the project folder.

Add the following:

```env
API_KEY=YOUR_WEATHERAPI_KEY
```

### 4. Get a free WeatherAPI key

Create a free account on **WeatherAPI** and copy your API key into the `.env` file.

### 5. Run the application

```bash
python main.py
```

---

## 📸 Example Output

```text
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

```text
Weather-App/
│
├── main.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

> **Note:** The `.env` file is **not included** in this repository because it contains your personal API key.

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

If you found this project helpful, consider giving it a ⭐ on GitHub!
