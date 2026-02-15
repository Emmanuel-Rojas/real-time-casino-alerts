# backend/app/main.py
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder
from .event_manager import EventManager
from .models import MachineEvent

app = FastAPI()
event_manager = EventManager()

@app.post("/event")
async def receive_event(event: MachineEvent):
    """
    Recibe eventos desde el simulador vía POST.
    """
    event_data = jsonable_encoder(event)  # convierte datetime a string ISO
    await event_manager.add_event(event_data)
    return JSONResponse(content={"status": "ok", "event": event_data})

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    await event_manager.register(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            await event_manager.add_event({"from_client": data})
    except WebSocketDisconnect:
        await event_manager.unregister(websocket)