import uvicorn
from fastapi import FastAPI

import logging
from api.routes import echo, health, book
from core.logs import setup_logging, LOGGING_CONFIG

# Set up logging when the application starts
setup_logging()
logger = logging.getLogger(__name__)  # Create a module-specific logger


def create_app() -> FastAPI:
    logger.info("Starting FastAPI application...")

    app = FastAPI(title="Template Project")
    app.include_router(health.router, prefix="/health", tags=["health"])
    app.include_router(echo.router, prefix="/echo", tags=["echo"])


    app.include_router(book.router, prefix="/book")
    return app


    return app


# Uvicorn entrypoint
app = create_app()

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=True,
        log_config=LOGGING_CONFIG
    )
