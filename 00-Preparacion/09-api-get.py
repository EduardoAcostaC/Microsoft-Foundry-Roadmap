import requests

url = "https://jsonplaceholder.typicode.com/users/1"

response = requests.get(url, timeout=10)

response.raise_for_status()

usuario = response.json()

print(f"Código HTTP: {response.status_code}")
print(f"ID: {usuario['id']}")
print(f"Nombre: {usuario['name']}")
print(f"Email: {usuario['email']}")
print(f"Ciudad: {usuario['address']['city']}")