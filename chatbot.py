import json
import random
from datetime import datetime

with open('intents.json', encoding='utf-8') as archivo:
    datos = json.load(archivo)

def obtener_respuesta(mensaje_usuario):

    mensaje_usuario = mensaje_usuario.lower().strip()

    # Hora actual
    if mensaje_usuario == "que hora es":
        return datetime.now().strftime(
            "La hora actual es %H:%M"
        )

    # Fecha actual
    if mensaje_usuario == "que dia es hoy":
        return datetime.now().strftime(
            "Hoy es %d/%m/%Y"
        )

    # Temperatura
    if "temperatura" in mensaje_usuario:
        return "La temperatura aproximada en Tepic es de 30°C."

    # Buscar preguntas del JSON
    for intent in datos['intents']:
        for patron in intent['patterns']:
            if patron.lower() in mensaje_usuario:
                return random.choice(intent['responses'])

    return "No entiendo tu pregunta."