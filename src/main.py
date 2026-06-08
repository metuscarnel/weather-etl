from extract import get_weather
from transform import transform_weather_data, valide_weather_data
from load import insert_weather_observation, insert_weather_rejection
def main():
    cities = open("cities.txt").read().splitlines()
    for city in cities:
        try:
            raw_data = get_weather(city)
            transformed_data = transform_weather_data(raw_data)
            verified_data = valide_weather_data(transformed_data)
            insert_weather_observation(verified_data)
            print(f"[OK] {city}")

        except Exception as e:
            print(f"[ERREUR] {city} : {e}")
            insert_weather_rejection(city, str(e))

       

if __name__ == "__main__":
    main()