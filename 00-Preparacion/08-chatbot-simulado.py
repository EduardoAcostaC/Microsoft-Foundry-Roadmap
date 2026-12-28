from message import Message

historial: list[Message] = []

respuestas = {
    "hola": "Hola, ¿en qué puedo ayudarte?",
    "horario": "Nuestro horario es de 9 a 18 horas.",
    "reportes": "Puedes consultar tus reportes en el portal."
}


def generar_respuesta(pregunta: str) -> str:

    pregunta = pregunta.lower().strip()

    return respuestas.get(
        pregunta,
        "No tengo una respuesta para esa pregunta."
    )


print("Asistente empresarial")
print("Escribe 'salir' para finalizar.\n")

while True:

    entrada = input("Tú: ").strip()

    if entrada.lower() == "salir":
        break

    try:

        if not entrada:
            raise ValueError("El mensaje no puede estar vacío.")

        historial.append(Message("user", entrada))

        respuesta = generar_respuesta(entrada)

        historial.append(Message("assistant", respuesta))

        print(f"Asistente: {respuesta}")

    except ValueError as error:
        print(f"Error: {error}")


print("\n--- HISTORIAL ---")

for mensaje in historial:
    mensaje.mostrar()