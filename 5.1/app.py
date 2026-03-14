from fastapi import FastAPI, Response, Request
from models import Login
import uuid

users = [{"username": "user", "password": "1234"}]

app = FastAPI()

sessions = {}

@app.post("/login")
async def auth(user: Login, response: Response):
    for u in users:
        if user.username == u["username"]:
            if user.password == u["password"]:
                session_token = str(uuid.uuid4())
                sessions[session_token] = user.username
                response.set_cookie(key="session_token", value=session_token, httponly=True, secure=True)
                return user
        return {"message": "Unauthorized"}

@app.get("/user")
async def get_user(request: Request):
    session_token = request.cookies.get("session_token")

    if not session_token or session_token not in sessions:
        return {"message": "Unauthorized"}

    username = sessions[session_token]

    return {"username": username}
