import asyncio
import websockets

BACKEND_WS_URL = "ws://localhost:8000/ws"

async def listen_events():
    try:
        async with websockets.connect(BACKEND_WS_URL) as websocket:
            print("Conectado al backend. Esperando eventos...")
            while True:
                message = await websocket.recv()
                print(f"Evento recibido: {message}")
    except websockets.ConnectionClosedOK:
        print("Conexión cerrada normalmente.")
    except websockets.ConnectionClosedError as e:
        print(f"Conexión cerrada con error: {e}")
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")

if __name__ == "__main__":
    try:
        asyncio.run(listen_events())
    except KeyboardInterrupt:
        print("Cliente detenido manualmente.")