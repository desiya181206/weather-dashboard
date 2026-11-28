# 🌤️ Weather Data Dashboard

A simple weather dashboard built with **Python + Streamlit + SQLite + Open-Meteo**.
Fetches live weather by city name, stores every reading in a local database,
and visualizes temperature, humidity, and wind trends over time.

## Features

- **Live weather** — temperature, humidity, wind speed, and condition
- **No API key required** — powered by [Open-Meteo](https://open-meteo.com/)
- **Historical storage** — every fetch is saved to SQLite automatically
- **Interactive charts** — line charts for temperature and humidity, bar chart for wind
- **Zero configuration** — clone, install, run

## Tech Stack

| Layer | Tool |
|---|---|
| UI | Streamlit |
| HTTP | requests |
| Storage | SQLite (stdlib `sqlite3`) |
| Charts | Streamlit built-in (`st.line_chart`, `st.bar_chart`) |
| Data source | Open-Meteo (free, no key) |

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/weather-dashboard.git
cd weather-dashboard