
import requests


url = "https://dog.ceo/api/breeds/image/random"

response = requests.get(url)
data = response.json()


image_url = data["message"]


image = requests.get(image_url)


with open("caine.jpg", "wb") as file:
    file.write(image.content)

print("Imaginea câinelui a fost salvată cu succes!")

