import json
import os
from pathlib import Path

from dotenv import load_dotenv

ruta = Path(__file__).parent / "config.json"

with ruta.open("r", encoding="utf-8") as archivo:
    config = json.load(archivo)

print(f"Aplicación: {config['application']}")
print(f"Modelo: {config['model']}")
print(f"Temperatura: {config['temperature']}")
print(f"Máximo de tokens: {config['max_tokens']}")

load_dotenv(Path(__file__).parent / ".env")

app_env = os.getenv("APP_ENV", "development")
app_name = os.getenv("APP_NAME")

print(f"Entorno: {app_env}")
print(f"Servicio: {app_name}")