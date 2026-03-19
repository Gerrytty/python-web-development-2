from fastapi import FastAPI, Cookie, Header
from fastapi.responses import JSONResponse, Response

from fastapi import Cookie

from pydantic import BaseModel, Field
from typing import Annotated
import uvicorn


app = FastAPI()


from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    # allow_origins=["https://myapp.com"],    # allowed domains
    # bad practice in production
    allow_origins=["*"],                      # allow everyone
    allow_methods=["GET", "POST"],            # allowed methods
    allow_headers=["Authorization"],          # allowed headers
    allow_credentials=True,                   # allow cookies
)


environment = "DEV"

@app.post("/login")
def login():
    response = JSONResponse(content={"message": "logged in"})
    response.set_cookie(
        key="session_id",
        value="111",
        httponly=True,               # not accessible via JS
        secure=environment=="PROD",  # HTTPS in PRODuction environment
        samesite="lax",              # CSRF protection
        max_age=3600,                # lifetime in seconds
    )
    return response


@app.post("/logout")
def logout():
    response = JSONResponse(content={"message": "logged out"})
    response.delete_cookie(key="session_id")
    return response


@app.get("/check_cookie")
def visit(response: Response, session_id: str = Cookie(default=None)):
    if session_id is None:
        return {"ok": False, "message": "cookie not found"}
    return {"ok": True, "value": session_id}


class CommonHeaders(BaseModel):
    x_api_key: str = Field(..., alias="x-api-key")


@app.get("/headers")
async def read_items(headers: Annotated[CommonHeaders, Header()]):
    return headers


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)