import requests
import os
from dotenv import load_dotenv

load_dotenv()
API_key = os.getenv("NASA_API_KEY")

url = f"https://api.nasa.gov/planetary/apod?api_key={API_key}"
params = {"api_key": API_key}

response = requests.get(url, params=params)
data = response.json()


# print("Title:", data["title"])
# print("Date:", data["date"])
# print("Explanation:", data["explanation"])
# print("Image URL:", data["url"])

print("Full response:", data)