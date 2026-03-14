from fastapi import FastAPI

app = FastAPI(title="ReferrAI Backend")

@app.get("/")
def root():
    return {"message": "ReferrAI backend running"}