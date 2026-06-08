DROP TABLE IF EXISTS weather_observations;
DROP TABLE IF EXISTS cities;

CREATE TABLE cities (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    country VARCHAR(100),
    latitude DOUBLE PRECISION,
    longitude DOUBLE PRECISION,
    UNIQUE (name, country)
);

CREATE TABLE weather_observations (
    id SERIAL PRIMARY KEY,
    city_id INTEGER NOT NULL,
    temperature DOUBLE PRECISION,
    feels_like DOUBLE PRECISION,
    humidity INTEGER,
    pressure INTEGER,
    uv_index DOUBLE PRECISION,
    sunrise TIMESTAMP,
    sunset TIMESTAMP,
    observation_time TIMESTAMP NOT NULL,
    inserted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_city
        FOREIGN KEY (city_id)
        REFERENCES cities(id),

    CONSTRAINT unique_city_observation_time
        UNIQUE (city_id, observation_time)
);

CREATE TABLE weather_rejections (
    id SERIAL PRIMARY KEY,
    city VARCHAR(100) NOT NULL,
    error_message TEXT NOT NULL,
    rejected_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)