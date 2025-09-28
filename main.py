from data.cities import cities
from src.weather_fetch import get_weather
from src.twitter_fetch import fetch_twitter_alerts
from src.news_fetch import fetch_news_alerts
from src.fusion_engine import assess_risk
from src.map_generator import generate_map

results = []

print("🚀 Starting Coastal Risk Analysis...\n")

for city, lat, lon in cities:
    print(f"🔍 Checking {city}...")

    weather = get_weather(lat, lon)
    print(f"   🌦 Weather data: {weather}")

    tweets = fetch_twitter_alerts(city)
    print(f"   Twitter alerts: {tweets}")

    news = fetch_news_alerts(city)
    print(f"   📰 News alerts: {news}")

    risk = assess_risk(weather, tweets, news)
    print(f"   ⚠️ Risk level: {risk}\n")

    results.append((city, lat, lon, risk, weather.get("desc", "N/A")))

# Save + notify
map_file = generate_map(results)
print(f"✅ Map generated: {map_file}")
