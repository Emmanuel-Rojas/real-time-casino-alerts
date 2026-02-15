# backend/app/event_manager.py
import asyncio
from typing import Any
from fastapi import WebSocket

EVENT_SEVERITY_MAP = {
    "DOOR_OPEN": "critical",
    "PRINTER_NO_PAPER": "critical",
    "HOPPER_EMPTY": "critical",
    "BILL_ACCEPTOR_JAM": "critical",
    "LOW_PAPER": "low",
    "LOW_INK": "low",
}

def classify_event(event_name: str) -> str:
    return EVENT_SEVERITY_MAP.get(event_name, "info")

class EventManager:
    def __init__(self):
        self.events = []
        self.clients = set()

    async def register(self, websocket: WebSocket):
        self.clients.add(websocket)
        print(f"Cliente conectado: {websocket.client}")

    async def unregister(self, websocket: WebSocket):
        self.clients.discard(websocket)
        print(f"Cliente desconectado: {websocket.client}")

    async def add_event(self, event: dict):
        severity = classify_event(event.get("event", ""))
        event["severity"] = severity
        self.events.append(event)
        await self.broadcast(event)

    async def broadcast(self, event: Any):
        if self.clients:
            message = str(event)
            results = await asyncio.gather(
                *[client.send_text(message) for client in self.clients],
                return_exceptions=True
            )
            # Si algún cliente falla, lo removemos
            for client, result in zip(list(self.clients), results):
                if isinstance(result, Exception):
                    print(f"Error enviando a cliente {client}: {result}")
                    await self.unregister(client)