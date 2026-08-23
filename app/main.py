from app.core.logging import setup_logging
from fastapi import FastAPI
from app.api.v1.routes import router as api_router

setup_logging()
app = FastAPI(title="FastAPI Starter Kit", version="1.0.0")

app.include_router(api_router, prefix="/api/v1")

@app.get("/")
def root():
    return {"message": "FastAPI Starter Kit is running"}
