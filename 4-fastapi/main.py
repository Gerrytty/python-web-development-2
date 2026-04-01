### server

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


@app.get("/items/{id}", response_class=HTMLResponse)
async def read_item(request: Request, id: str):
    return templates.TemplateResponse(
        request=request, name="item_with_url_for.html", context={"id": id}
    )


from collections.abc import AsyncIterable
from asyncio import sleep
from pydantic import BaseModel


class User(BaseModel):
    name: str


users = [User(name="Mark"), User(name="Pavel"), User(name="Peter")]


@app.get("/users/stream")
async def stream_items() -> AsyncIterable[User]:
    for user in users:
        await sleep(3)
        yield user


from fastapi.sse import EventSourceResponse


@app.get("/users/stream_event_source", response_class=EventSourceResponse)
async def sse_items() -> AsyncIterable[User]:
    for user in users:
        await sleep(3)
        yield user


from fastapi import WebSocket
from starlette.websockets import WebSocketDisconnect


@app.websocket("/ws")
async def ws(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            data = await websocket.receive_text()
            if data == "ping":
                response_msg = "pong"
            else:
                response_msg = f"echo: {data}"
            await websocket.send_text(response_msg)
    except WebSocketDisconnect:
        print("client disconnected")


@app.get("/hello")
def hello():
    return "Hello!"

# import uvicorn
#
# uvicorn.run(app, host="0.0.0.0", port=8001)