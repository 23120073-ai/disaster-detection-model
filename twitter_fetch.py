import tweepy
import time
from config.keys import TWITTER_BEARER_TOKEN

def fetch_twitter_alerts(city, limit=20):
    client = tweepy.Client(bearer_token=TWITTER_BEARER_TOKEN)

    query = f"{city} (flood OR cyclone OR tsunami OR storm OR rain) -is:retweet lang:en"
    
    try:
        tweets = client.search_recent_tweets(query=query, max_results=limit)
        alerts = [t.text for t in tweets.data] if tweets.data else []
        return alerts

    except tweepy.errors.TooManyRequests:
        print("Rate limit exceeded. Waiting for 15 minutes before retrying...")
        time.sleep(15 * 60)  # wait 15 minutes
        return fetch_twitter_alerts(city, limit)

    except Exception as e:
        print(f"Error fetching tweets for {city}: {e}")
        return []
