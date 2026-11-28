import streamlit as st
import pandas as pd

import database
import weather_api

st.set_page_config(page_title="Weather Dashboard", page_icon="🌤️", layout="wide")
database.init_db()

WEATHER_CODE_MAP = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    71: "Slight snow",
    73: "Moderate snow",
    75: "Heavy snow",
    95: "Thunderstorm",
}

st.title("🌤️ Weather Data Dashboard")
st.caption("Live weather via Open-Meteo · History stored in SQLite")

with st.sidebar:
    st.header("Location")
    city_input = st.text_input("City name", value="London", placeholder="e.g. Tokyo")
    fetch = st.button("Fetch Weather", type="primary", use_container_width=True)

if fetch:
    if not city_input.strip():
        st.warning("Enter a city name first.")
    else:
        with st.spinner("Resolving city and fetching weather..."):
            try:
                location = weather_api.geocode_city(city_input.strip())
            except Exception as exc:
                st.error(f"Geocoding failed: {exc}")
                location = None

        if location is None:
            st.error(f"Could not find a city called **{city_input}**. Try a different name.")
        else:
            name, lat, lon, country = location
            try:
                weather = weather_api.fetch_current_weather(lat, lon)
                database.save_reading(name, country, weather)
                st.success(f"Reading saved for {name}, {country}.")
            except Exception as exc:
                st.error(f"Failed to fetch weather: {exc}")

# ── Current metrics for the most recently viewed city ──────────────
if "last_city" not in st.session_state:
    st.session_state.last_city = None

if fetch and "name" in locals() and location:
    st.session_state.last_city = name

current_city = st.session_state.last_city

if current_city:
    history = database.load_history(current_city, limit=1)
    if history:
        latest = history[0]
        st.subheader(f"Current conditions in {current_city}")
        col1, col2, col3 = st.columns(3)
        col1.metric("🌡️ Temperature", f"{latest['temperature']:.1f} °C")
        col2.metric("💧 Humidity", f"{latest['humidity']:.0f} %")
        col3.metric("💨 Wind speed", f"{latest['wind_speed']:.1f} km/h")
        if fetch and "weather" in locals():
            code = weather.get("weather_code")
            if code in WEATHER_CODE_MAP:
                st.info(f"Condition: **{WEATHER_CODE_MAP[code]}**")

    # ── Historical charts ──────────────────────────────────────────
    st.divider()
    st.subheader("Historical trends")

    rows = database.load_history(current_city, limit=200)
    if len(rows) < 2:
        st.caption("Fetch more readings for this city to see trends.")
    else:
        df = pd.DataFrame(rows)
        df["observed_at"] = pd.to_datetime(df["observed_at"])
        df = df.sort_values("observed_at")

        st.markdown("**Temperature (°C)**")
        st.line_chart(df.set_index("observed_at")["temperature"])

        st.markdown("**Humidity (%)**")
        st.line_chart(df.set_index("observed_at")["humidity"])

        st.markdown("**Wind speed (km/h)**")
        st.bar_chart(df.set_index("observed_at")["wind_speed"])
else:
    st.info("Enter a city in the sidebar and click **Fetch Weather** to begin.")