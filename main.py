import requests
import os
from dotenv import load_dotenv
load_dotenv()

api_key = os.getenv("api_key")

base_url = "https://api.openweathermap.org/data/2.5/"

def get_city_weather(city):
    try:
        endpoint = f"{base_url}weather?q={city}&appid={api_key}&units=metric"
        response = requests.get(endpoint)
        return response
    except Exception as e:
         print("Something went wrong! ", e)

def main() :
    city_name = input("Enter city name ")
    response = get_city_weather(city_name)

    if (response.status_code == 404):
        print("City not found")
        return

    jsonResponse = response.json()

    print("Raw JSON Response ", jsonResponse)
    print("Place: ", jsonResponse["name"])
    print("Weather: ", jsonResponse["weather"][0]["main"])
    print(jsonResponse["weather"][0]["description"])
    print("Temperature: ", jsonResponse["main"]["temp"])
    print("Feels like: ", jsonResponse["main"]["feels_like"])

main()