def assess_risk(weather_data, twitter_alerts, news_alerts):
    risk_score = 0

    if weather_data.get("storm"):
        risk_score += 1
    if len(twitter_alerts) > 2:
        risk_score += 1
    if len(news_alerts) > 0:
        risk_score += 1

    if risk_score >= 2:
        return "HIGH"
    elif risk_score == 1:
        return "MEDIUM"
    else:
        return "LOW"
