import pytest

from src.transform import validate_weather_data

def test_validate_weather_data_accepts_valid_data():
    data = {
        "temperature": 20.5,
        "humidity": 60,
        "pressure": 1013,
    }

    result = validate_weather_data(data)

    assert result == data


def test_validate_weather_data_rejects_invalid_temperature():
    data = {
        "temperature": -500,
        "humidity": 60,
        "pressure": 1013,
    }

    with pytest.raises(ValueError):
        validate_weather_data(data)