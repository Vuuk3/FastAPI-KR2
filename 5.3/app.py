from fastapi import FastAPI, Response, Request
from models import Login
import uuid
from itsdangerous import BadSignature, URLSafeTimedSerializer
from time import time


users = [{"username": "user", "password": "1234"}]

app = FastAPI()

sessions = {}

token_serializer = URLSafeTimedSerializer(secret_key="Артур - лучший!")

@app.post("/login")
async def auth(user: Login, response: Response):
    for u in users:
        if user.username == u["username"]:
            if user.password == u["password"]:
                id = str(uuid.uuid4())
                timestamp = str(int(time()))
                token = token_serializer.dumps({"id": id, "time": timestamp})
                session_token = f"{id}.{timestamp}.{token}"
                sessions[session_token] = {"id": id, "time": timestamp,"username": user.username}
                response.set_cookie(key="session_token", value=session_token, httponly=True, secure=True, max_age=300)
                return user
    response.status_code = 401
    return {"message": "Unauthorized"}

@app.get("/profile")
async def get_user(request: Request, response: Response):
    session_token = request.cookies.get("session_token")
    if not session_token or session_token not in sessions:
        return {"message": "Unauthorized"}

    id, timestamp, token = str(session_token).split(".", 2)
    try:
        data = token_serializer.loads(token)
    except BadSignature:
        return {"message": "Unauthorized"}

    if data["id"] != id or data["time"] != timestamp:
        return {"message": "Invalid session"}

    now = int(time())
    difference = now - int(timestamp)
    if difference > 300:
        return {"message": "Session expired"}

    if 180 <= difference < 300:
        new_time = str(int(time()))
        new_token = token_serializer.dumps({"id": id, "time": new_time})
        username = sessions[session_token]["username"]
        new_session_token = f"{id}.{new_time}.{new_token}"
        response.set_cookie(key="session_token", value=new_session_token, httponly=True, secure=True, max_age=300)
        del sessions[session_token]
        sessions[new_session_token] = {"id": id, "time": new_time, "username": username}

        return {"username": sessions[new_session_token]["username"]}
 
    return {"username": sessions[session_token]["username"]}

