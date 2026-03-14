from fastapi import FastAPI
from models import UserCreate

users = []

app = FastAPI()

@app.post("/create_user")
async def feedback(user: UserCreate):
    users.append(user)
    return user
