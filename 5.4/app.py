from fastapi import FastAPI, Header, HTTPException
from typing import Optional


app = FastAPI()

@app.get("/headers")
async def get(user_agent: Optional[str] = Header(default=None), accept_language: Optional[str] = Header(default=None)):
    if not user_agent or not accept_language:
        raise HTTPException(status_code=400, detail="Required headers are missing")
    return {"User-Agent": user_agent, "Accept-Language": accept_language}
