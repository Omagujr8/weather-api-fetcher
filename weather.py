import requests
import os
from dotenv import load_dotenv
import json

load_dotenv()

API_KEY = os.getenv('API_KEY')

def get_weather(city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url, timeout=5)

        if response.status_code != 200:
            print(f"Faileed to fetch weather data for '{city}'. HTTP Status Code: {response.status_code}")
            return
        
        data = response.json()

        if data.get('cod') != 200:
            print(f"Error: City '{city}' not found")
            return
        
        save_search(city)

        #Extract data
        temp = data["main"]["temp"]
        description = data["weather"][0]["description"]
        humidity = data["main"]["humidity"]
        wind_speed = data["wind"]["speed"]

        # Output
        print(f"\n🌍 Weather in {city.title()}:")
        print(f"🌡️ Temperature: {temp}°C")
        print(f"🌤️ Condition: {description}")
        print(f"💧 Humidity: {humidity}%")
        print(f"🌬️ Wind Speed: {wind_speed} m/s")

    except requests.exceptions.Timeout:
        print("⚠️ Request timed out. Check your internet.")

    except requests.exceptions.ConnectionError:
        print("⚠️ No internet connection.")

    except Exception as e:
        print("⚠️ Unexpected error:", e)


def save_search(city):
    try:
        with open("history.json", "r") as file:
            history = json.load(file)
    except:
        history = []

    history.append(city)

    with open("history.json", "w") as file:
        json.dump(history, file)