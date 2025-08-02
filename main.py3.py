import requests
from datetime import datetime
import pytz

# INSERT YOUR API KEYS BELOW
WEATHER_API_KEY = 'YOUR_OPENWEATHER_API_KEY'
NEWS_API_KEY = 'YOUR_NEWSAPI_KEY'

def get_weather(city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        desc = data["weather"][0]["description"]
        temp = data["main"]["temp"]
        return f"The weather in {city.title()} is {desc} with a temperature of {temp}°C."
    else:
        return "Sorry, I couldn't find weather info for that city."

def get_news():
    url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={NEWS_API_KEY}"
    response = requests.get(url)
    if response.status_code == 200:
        articles = response.json()["articles"][:5]
        headlines = "\n".join([f"- {article['title']}" for article in articles])
        return f"Here are the top news headlines:\n{headlines}"
    else:
        return "Sorry, I couldn't fetch the news right now."

def get_time(city):
    try:
        timezone = pytz.timezone(city)
        time = datetime.now(timezone).strftime("%Y-%m-%d %H:%M:%S")
        return f"The current time in {city} is {time}."
    except:
        return "Sorry, I couldn't find that city. Use format like 'Europe/London'."

def respond(message):
    message = message.lower()

    if "weather" in message:
        city = message.split("weather in")[-1].strip()
        return get_weather(city)

    elif "news" in message:
        return get_news()

    elif "time in" in message:
        city = message.split("time in")[-1].strip()
        return get_time(city)

    elif "bye" in message:
        return "Goodbye! Stay safe out there."

    else:
        return "Try asking: 'weather in Lagos', 'time in Asia/Tokyo', or 'news'."

# Main loop
print("Hello! I can give you weather updates, news, and time. Type 'bye' to exit.")
while True:
    user = input("You: ")
    if "bye" in user.lower():
        print("Bot:", respond(user))
        break
    print("Bot:", respond(user))
