# Weather ETL Pipeline

## Overview

This project implements a complete ETL (Extract, Transform, Load) pipeline in Python to collect weather data from the OpenWeather API and store it in a PostgreSQL database.

The pipeline:

1. Extracts weather data from the OpenWeather API.
2. Transforms and validates the data.
3. Loads valid observations into PostgreSQL.
4. Stores rejected records and validation errors separately.
5. Logs pipeline execution events.

## Architecture

text OpenWeather API         │         ▼     Extract         │         ▼    Transform         │         ▼    Validation       ├── Valid Data ──► PostgreSQL       └── Invalid Data ─► weather_rejections 

## Technologies

- Python
- PostgreSQL
- Requests
- Psycopg2
- Python-dotenv

## Project Structure

text weather-etl/ │ ├── src/ │   ├── extract.py │   ├── transform.py │   ├── load.py │   └── main.py │ ├── sql/ │   └── create_tables.sql │ ├── cities.txt ├── requirements.txt ├── .env.example └── README.md 

## Database Schema

### cities

Stores static information about monitored cities.

### weather_observations

Stores validated weather observations.

### weather_rejections

Stores rejected records and validation errors.

## Features

- Multi-city processing
- Data validation
- Duplicate prevention
- Error logging
- Rejected records tracking
- PostgreSQL integration

## Installation

Create a virtual environment:

bash python -m venv venv source venv/bin/activate 

Install dependencies:

bash pip install -r requirements.txt 

Configure environment variables:

bash cp .env.example .env 

Fill in your PostgreSQL credentials and OpenWeather API key.

## Running the Pipeline

bash python src/main.py 

## Future Improvements

- Docker containerization
- Airflow orchestration
- Automated scheduling
- Unit testing
- CI/CD pipeline
- Data warehouse integration
- Cloud deployment
