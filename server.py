from fastapi import FastAPI, WebSocket, Request, WebSocket, WebSocketDisconnect, HTTPException
import uvicorn

app = FastAPI()
active_websocket = None 

#forwards incoming reqests to listening clients
@app.post("/webhook")
async def forward_webhook():
    global active_websocket

    if active_websocket is None:
        raise HTTPException(
            status_code=503,
            detail="No websocket client connected"
        )

    body = await request.body()
    message = body.decode("utf-8")

    try:
        await active_websocket.send_text(message)
    except Exception as e:
        pass
    
    return {"status": "forwarded"}

#listens for and accepts websockets
@app.websocket("/tunnel")
async def accept_webhook(websocket: WebSocket):
    global active_websocket
    
    await websocket.accept()
    active_websocket = websocket

    try:
        while True:
            message = await websocket.receive_text()
            print(f"Received: {message}")
            await websocket.send_text(f"Echo: {message}")
    except WebSocketDisconnect:
        pass

    finally:
        if active_websocket is websocket:
            active_websocket = None

if __name__ == "__main__":
    uvicorn.run(app, port=5000)