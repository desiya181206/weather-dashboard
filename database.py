import sqlite3
from datetime import datetime

DB_PATH = "weather_history.db"


def init_db():
    """Create the table if it does not exist."""
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS weather_readings (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                city        TEXT    NOT NULL,
                country     TEXT,
                observed_at TEXT    NOT NULL,
                temperature REAL    NOT NULL,
                humidity    REAL    NOT NULL,
                wind_speed  REAL    NOT NULL,
                fetched_at  TEXT    NOT NULL
            )
            """
        )
        conn.execute(
            """
            CREATE UNIQUE INDEX IF NOT EXISTS idx_city_observed
            ON weather_readings (city, observed_at)
            """
        )


def save_reading(city, country, weather):
    """Insert a reading. Duplicate (city, observed_at) pairs are ignored."""
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            INSERT OR IGNORE INTO weather_readings
                (city, country, observed_at, temperature, humidity, wind_speed, fetched_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                city,
                country,
                weather["observed_at"],
                weather["temperature"],
                weather["humidity"],
                weather["wind_speed"],
                datetime.utcnow().isoformat(),
            ),
        )


def load_history(city, limit=200):
    """Return recent readings for a city as a list of dicts."""
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            """
            SELECT observed_at, temperature, humidity, wind_speed
            FROM weather_readings
            WHERE city = ?
            ORDER BY observed_at DESC
            LIMIT ?
            """,
            (city, limit),
        ).fetchall()
    return [dict(row) for row in rows]