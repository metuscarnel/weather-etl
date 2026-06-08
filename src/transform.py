from datetime import datetime

def transform_weather_data(raw_data):
    return {
        "city": raw_data["name"],
        "longitude": raw_data["coord"]["lon"],
        "latitude": raw_data["coord"]["lat"],
        "country": raw_data["sys"]["country"],
        "temperature": raw_data["main"]["temp"],
        "feels_like": raw_data["main"]["feels_like"],
        "humidity": raw_data["main"]["humidity"],
        "pressure": raw_data["main"]["pressure"],
        "uv_index": None,
        "sunrise": datetime.fromtimestamp(raw_data["sys"]["sunrise"]),
        "sunset": datetime.fromtimestamp(raw_data["sys"]["sunset"]),
        "observation_time": datetime.fromtimestamp(raw_data["dt"]),
    }
def valide_weather_data(data):
    if data["temperature"] is None:

        raise ValueError("Temperature is missing")

    if not (-100 <= data["temperature"] <= 70):

        raise ValueError(

            f"Invalid temperature: {data['temperature']}"

        )

    if not (0 <= data["humidity"] <= 100):

        raise ValueError(

            f"Invalid humidity: {data['humidity']}"

        )

    return data