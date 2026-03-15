from fastapi import FastAPI
from app.api.authRoutes import router as auth_router
from app.database.database import Base, engine

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(auth_router)