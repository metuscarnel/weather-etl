from extract import get_weather
from transform import transform_weather_data
from load import insert_weather_observation
def main():
    cities = open("cities.txt").read().splitlines()
    for city in cities:
        try:
            raw_data = get_weather(city)
            transformed_data = transform_weather_data(raw_data)
            insert_weather_observation(transformed_data)
            print(f"[OK] {city}")

        except Exception as e:
            print(f"[ERREUR] {city} : {e}")
       

if __name__ == "__main__":
    main()