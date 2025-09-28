import folium

def generate_map(results, filename="map.html"):
    # Base map centered around India
    m = folium.Map(location=[20.5937, 78.9629], zoom_start=5)

    for city, lat, lon, risk, weather_desc in results:
        color = "green"
        if risk == "Medium":
            color = "orange"
        elif risk == "High":
            color = "red"

        folium.Marker(
            [lat, lon],
            popup=f"<b>{city}</b><br>Weather: {weather_desc}<br>Risk: {risk}",
            icon=folium.Icon(color=color)
        ).add_to(m)

    # Save map
    m.save(filename)
    return filename   # ✅ Return filename for main.py to use
