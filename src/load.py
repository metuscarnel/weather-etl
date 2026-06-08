import os
import psycopg2
from dotenv import load_dotenv


load_dotenv()


def get_connection():
    return psycopg2.connect(
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
    )


def get_or_create_city(cursor, data):
    cursor.execute(
        """
        SELECT *
        FROM cities
        WHERE name = %s AND country = %s;
        """,
        (data["city"], data["country"])
    )

    result = cursor.fetchone()
    return result 

    


def insert_weather_observation(data):
    conn = get_connection()
    cursor = conn.cursor()
    city = get_or_create_city(cursor, data)
    if city is None:
        cursor.execute(
            """
            INSERT INTO cities (name, country, longitude, latitude)
            VALUES (%s, %s, %s, %s)
            RETURNING id;
            """,
            (data["city"], data["country"], data["longitude"], data["latitude"])
        )
        city_id = cursor.fetchone()[0]
    else:
        city_id = city[0]
    cursor.execute(
        """
        INSERT INTO weather_observations (city_id, temperature, feels_like, humidity, pressure, uv_index, sunrise, sunset, observation_time)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s) ON CONFLICT (city_id, observation_time) DO NOTHING;
        """,
        (
            city_id,
            data["temperature"],
            data["feels_like"],
            data["humidity"],
            data["pressure"],
            data["uv_index"],
            data["sunrise"],
            data["sunset"],
            data["observation_time"]
        )
    )
    conn.commit()
    cursor.close()
    conn.close()


def insert_weather_rejection(city, error_message):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
            INSERT INTO weather_rejections (city, error_message)
            VALUES (%s, %s);
            """,
            (city, error_message)
        )

        conn.commit()

    except Exception:
        conn.rollback()
        raise

    finally:
        cursor.close()
        conn.close()