import requests


def consultar_usuario(usuario_id: int):

    url = (
        "https://jsonplaceholder.typicode.com"
        f"/users/{usuario_id}"
    )

    try:

        response = requests.get(url, timeout=10)

        response.raise_for_status()

        usuario = response.json()

        print(f"Nombre: {usuario['name']}")
        print(f"Email: {usuario['email']}")

        return usuario

    except requests.exceptions.Timeout:
        print("Se agotó el tiempo de espera.")

    except requests.exceptions.ConnectionError:
        print("No fue posible conectar con la API.")

    except requests.exceptions.HTTPError as error:

        codigo = error.response.status_code

        if codigo == 404:
            print("El usuario no existe.")

        elif codigo == 429:
            print("Se alcanzó el límite de solicitudes.")

        else:
            print(f"Error HTTP: {codigo}")

    except requests.exceptions.RequestException as error:
        print(f"Error en la solicitud: {error}")

    return None


# consultar_usuario(1)

consultar_usuario(9999)

# Tu primer reto
# Modifica la función para:
# 1. Solicitar el ID desde la consola mediante input().
user_id = input("Ingrese el ID del usuario: ")

# 2. Validar que sea un número entero positivo.
if not user_id.isdigit():
    print("Por favor, ingrese un número entero positivo.")
else:
    user_id = int(user_id)
    # 3. Mostrar el nombre y correo del usuario.
    # 4. Controlar correctamente los errores.
    consultar_usuario(user_id)

