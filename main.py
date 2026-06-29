from contextlib import asynccontextmanager

from fastapi import FastAPI
from loguru import logger

from app.core.config import get_settings
from app.core.logger import configure_logging
from app.api.webhook import router as webhook_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    configure_logging()

    settings = get_settings()

    logger.info(f"Starting {settings.app_name}")
    logger.info(f"Environment : {settings.app_env}")
    logger.info(f"Version     : {settings.app_version}")

    yield

    logger.info("Application stopped")


settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    lifespan=lifespan,
)

app.include_router(webhook_router)


@app.get("/")
async def root():
    return {
        "application": settings.app_name,
        "version": settings.app_version,
        "environment": settings.app_env,
    }


@app.get("/health")
async def health():
    return {
        "status": "UP",
        "environment": settings.app_env,
    }
    