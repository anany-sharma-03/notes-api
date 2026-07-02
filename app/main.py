from app.routes import router
from fastapi import FastAPI
from app.database import Base,engine


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Notes API",
    description="A REST API for managing notes built with FastAPI and PostgreSQL.",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Notes API!"
    }


app.include_router(router)