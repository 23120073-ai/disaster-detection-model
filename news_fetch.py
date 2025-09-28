import requests
from config.keys import NEWS_API_KEY

def fetch_news_alerts(city):
    url = f"https://newsapi.org/v2/everything?q={city}+flood+OR+cyclone+OR+tsunami&apiKey={NEWS_API_KEY}"
    r = requests.get(url)
    data = r.json()

    alerts = []
    if data.get("articles"):
        for article in data["articles"][:5]:
            alerts.append(article["title"])
    return alerts
