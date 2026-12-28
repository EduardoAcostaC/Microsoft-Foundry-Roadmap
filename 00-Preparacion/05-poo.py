from message import Message

mensaje = Message(
    "user",
    "Necesito consultar un reporte"
)

mensaje.mostrar()

print(mensaje.to_dict())

historial = [
    Message("system", "Eres un asistente."),
    Message("user", "Hola"),
    Message("assistant", "Hola, ¿cómo puedo ayudarte?")
]

for mensaje in historial:
    mensaje.mostrar()

# Tu reto: agrega un método que permita obtener solamente el contenido de un mensaje
# y otro método que indique si el mensaje fue escrito por el usuario.

print(f"Contenido del mensaje: {mensaje.obtener_contenido()}")
print(f"¿El mensaje fue escrito por el usuario? {mensaje.es_usuario()}")

# Utilizando la clase Message del laboratorio anterior, intenta realizar estas operaciones:
# - Mostrar el número total de mensajes.
print(f"\nTotal de mensajes: {len(historial)}")

# - Filtrar los mensajes del usuario.
mensajes_usuario = [msg for msg in historial if msg.es_usuario()]
print(f"\nMensajes del usuario: {len(mensajes_usuario)}")

# - Obtener una lista con todos los contenidos.
contenidos = [msg.obtener_contenido() for msg in historial]
print(f"\nContenidos de todos los mensajes: {contenidos}")

# - Verificar si existe al menos un mensaje del asistente.
existe_asistente = any(msg.role == "assistant" for msg in historial)
print(f"\n¿Existe al menos un mensaje del asistente? {existe_asistente}")

# - Convertir todos los objetos Message a diccionarios.
mensajes_dict = [msg.to_dict() for msg in historial]
print(f"\nMensajes como diccionarios: {mensajes_dict}")

