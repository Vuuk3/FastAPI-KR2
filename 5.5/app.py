from fastapi import FastAPI, Header, Response
from models import CommonHeaders
from typing import Annotated
from datetime import datetime


app = FastAPI()

@app.get("/headers")
async def get(headers: Annotated[CommonHeaders, Header()]):
    return {"User-Agent": headers.user_agent, "Accept-Language": headers.accept_language}

@app.get("/info")
async def info(headers: Annotated[CommonHeaders, Header()], response: Response):
    response.headers["X-Server-Time"] = datetime.utcnow().isoformat()
    return {"User-Agent": headers.user_agent, "Accept-Language": headers.accept_language, "message": "Добро пожаловать! Ваши заголовки успешно обработаны."}


