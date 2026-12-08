import requests

nume=input('introduceti un nume:')

url = f"https://api.nationalize.io/?name={nume}"

raspuns=requests.get(url)
date=raspuns.json()

print("Numele:", date["name"])
print("Tari de provenienta:")   

for tara in date["country"]:
    print("Tara:", tara["country_id"])
    print("Probabilitate:", round(tara["probability"] * 100, 2), "%")
    

