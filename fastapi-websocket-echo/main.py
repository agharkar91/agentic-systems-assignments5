from fastapi import FastAPI, HTTPException, websockets,WebSocketDisconnect
from fastapi.responses import HTMLResponse
from pathlib import Path



app = FastAPI()

#rendering client.html as an html response at the root endpoint
@app.get("/", response_class=HTMLResponse)
async def home():
    content = Path("client.html").read_text()
    return HTMLResponse(content=content)

@app.websocket("/ws")
async def websocket_endpoint(websocket: websockets.WebSocket):
    await websocket.accept() #connect has been established through websocket
    try:
        while True:
            data = await websocket.receive_text() #receive text data from the client
            print(f"Server received: {data}")
            #server sends acknowledgement back to the client
            response= "Server received: " + data
            await websocket.send_text(response)
    except WebSocketDisconnect:
        print("Client disconnected")
    