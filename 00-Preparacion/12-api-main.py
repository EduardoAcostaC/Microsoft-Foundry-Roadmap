import requests

from services.api_service import ApiService


api = ApiService(
    "https://jsonplaceholder.typicode.com"
)

try:

    usuario = api.get("users/1")

    print("=== CONSULTA DE USUARIO ===")

    print(f"Nombre: {usuario['name']}")
    print(f"Email: {usuario['email']}")

    datos = {
        "title": "Reporte generado",
        "body": "Solicitud desde Python",
        "userId": usuario["id"]
    }

    resultado = api.post("posts", datos)

    print("\n=== REGISTRO SIMULADO ===")
    print(resultado)

except requests.exceptions.RequestException as error:

    print(f"Error de comunicación: {error}") 