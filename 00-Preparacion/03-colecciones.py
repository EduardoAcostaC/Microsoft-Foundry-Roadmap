mensajes = [
    {
        "role": "system",
        "content": "Eres un asistente empresarial."
    },
    {
        "role": "user",
        "content": "¿Cuál es el horario de atención?"
    },
    {
        "role": "assistant",
        "content": "De lunes a viernes, de 9 a 18 horas."
    },
    {
        "role": "user",
        "content": "¿Dónde se encuentra la oficina?"
    },
    {
        "role": "assistant",
        "content": "La oficina está ubicada en la calle Principal 123, Ciudad."
    }
]

for mensaje in mensajes:
    if(mensaje["role"] == 'user'):
        print(f"{mensaje['role'] }: {mensaje['content']}")

print(f"\nTotal de mensajes: {len(mensajes)}")