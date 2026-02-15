import requests
from datetime import datetime
import random
import time

# URL del backend
BACKEND_URL = "http://localhost:8000/event"

# Datos de prueba
ZONES = ["Zona A", "Zona B", "Zona C"]
EVENTS = ["PRINTER_NO_PAPER", "DOOR_OPEN", "LOW_PAPER", "MACHINE_BACK_IN_SERVICE"]

def generate_event(machine_id: int):
    event = {
        "machine_id": random.randint(1, 50),
        "zone": random.choice(ZONES),
        "event": random.choice(EVENTS),
        "timestamp": datetime.now().isoformat()
    }
    return event

def send_event(event):
    response = requests.post(BACKEND_URL, json=event)
    print(f"Evento enviado: {event}")
    print(f"Respuesta backend: {response.json()}")

if __name__ == "__main__":
    machine_id = 1
    while True:
        event = generate_event(machine_id)
        send_event(event)
        time.sleep(15)  # cada 30 segundos se envía un evento
