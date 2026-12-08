


import requests

url = "https://geocoding-api.open-meteo.com/v1/search?name=Bucuresti&count=1&language=ro&format=json"

raspuns = requests.get(url)
date = raspuns.json()

lat = date["results"][0]["latitude"]
lon = date["results"][0]["longitude"]

url_vreme = "https://api.open-meteo.com/v1/forecast"

parametri = {
    "latitude": lat,
    "longitude": lon,
    "current": "temperature_2m"
}

raspuns = requests.get(url_vreme, params=parametri)
date = raspuns.json()

temperatura = date["current"]["temperature_2m"]

print("Temperatura in Bucuresti este:", temperatura, "°C")
