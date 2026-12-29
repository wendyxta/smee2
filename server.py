from fastapi import FastAPI, WebSocket
import uvicorn

app = FastAPI()

#forwards incoming reqests to listening clients
@app.post("/webhook")
def forward_webhook():
    pass

#listens for and accepts websockets
@app.websocket("/tunnel")
async def accept_webhook(websocket: WebSocket):
    await websocket.accept()

    while True:
        message = await websocket.receive_text()
        print(f"Received: {message}")
        await websocket.send_text(f"Echo: {message}")

if __name__ == "__main__":
    uvicorn.run(app, port=5000)