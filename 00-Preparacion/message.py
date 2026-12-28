class Message:

    def __init__(self, role: str, content: str):
        self.role = role
        self.content = content

    def mostrar(self):
        print(f"{self.role}: {self.content}")

    def to_dict(self) -> dict:
        return {
            "role": self.role,
            "content": self.content
        }

    def obtener_contenido(self) -> str:
        return self.content

    def es_usuario(self) -> bool:
        return self.role == "user"
