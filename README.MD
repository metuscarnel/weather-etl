Construction d'une pipeline qui :
- extraire les données Meteo d'une ville à partir d'une API
- les nettoyer ( champs inutiles, format inadéquats)
- insère dans ube BD Postgre
- garde un historique des relevés
- faire des analyses SQL Simples


Première phase de transform : Enquête analytique.
Une seule observation par ville et par observation_time (moment de l'observation renvoyée par l'api)