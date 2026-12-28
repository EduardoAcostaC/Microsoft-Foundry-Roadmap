def crear_mensaje(rol: str, contenido: str) -> dict:
    return {
        "role": rol,
        "content": contenido
    }


def mostrar_mensaje(mensaje: dict) -> None:
    print(f"{mensaje['role']}: {mensaje['content']}")


mensaje = crear_mensaje(
    "user",
    "Genera un reporte de asistencia"
)

mostrar_mensaje(mensaje)