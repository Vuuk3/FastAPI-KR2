from fastapi import FastAPI, Response, Request
from models import Login
import uuid
from itsdangerous import BadSignature, URLSafeTimedSerializer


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
                token = token_serializer.dumps(id)
                session_token = id + "." +  str(token)
                sessions[session_token] = {"id": id, "username": user.username}
                response.set_cookie(key="session_token", value=session_token, httponly=True, secure=True)
                return user
    return {"message": "Unauthorized"}

@app.get("/profile")
async def get_user(request: Request):
    session_token = request.cookies.get("session_token")
    token = ".".join(str(session_token).split(".")[1:])
    try:
        data = token_serializer.loads(token, max_age=20)
    except BadSignature:
        return {"message": "Unauthorized"}
    
    id = sessions[session_token]["id"]
    if not session_token or session_token not in sessions or data != id:
        return {"message": "Unauthorized"}

    return {"usrname": sessions[session_token]["username"]}
