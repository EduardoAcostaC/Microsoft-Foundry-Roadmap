import requests

url = "https://jsonplaceholder.typicode.com/posts"

datos = {
    "title": "Solicitud de reporte",
    "body": "Generar reporte mensual de asistencia",
    "userId": 1
}

headers = {
    "Accept": "application/json",
    "Content-Type": "application/json"
}

response = requests.post(
    url,
    json=datos,
    headers=headers,
    timeout=10
)

response.raise_for_status()

print(f"Código HTTP: {response.status_code}")
print(response.json())