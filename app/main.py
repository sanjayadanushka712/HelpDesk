from fastapi import FastAPI

from app.core.config import settings
from app.core.logging import setup_logger
from app.api.routers.products import router as product_router


setup_logger()

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version
)


@app.get("/")
def home():
    return {
        "message": "Welcome to HelpDesk API"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.get("/api/v1/info")
def info():
    return {
        "application": settings.app_name,
        "version": settings.app_version,
        "environment": settings.app_env
    }


app.include_router(
    product_router,
    prefix="/api/v1",
    tags=["Products"]
)