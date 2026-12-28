from message import Message


def procesar_mensaje(contenido: str) -> Message:

    if not contenido.strip():
        raise ValueError("El mensaje no puede estar vacío.")

    return Message("user", contenido)


try:
    entrada = input("Escribe tu mensaje: ")

    mensaje = procesar_mensaje(entrada)

    mensaje.mostrar()

except ValueError as error:
    print(f"Error de validación: {error}")

finally:
    print("Solicitud procesada.")