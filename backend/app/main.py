# uvicorn app.main:app --reload

from fastapi import FastAPI
from app.database.database import engine

app = FastAPI(title="ReferrAI Backend")

@app.get("/")
def root():
    return {"message": "ReferrAI backend running"}


@app.get("/db-test")
def db_test():
    try:
        engine.connect()
        return {"status": "DB connected"}
    except:
        return {"status": "DB failed"}