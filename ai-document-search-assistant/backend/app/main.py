import logging

from fastapi import FastAPI
from app.db.init_db import init_db
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import router
from app.config import settings
from app.core.logging import setup_logging

setup_logging()
logger = logging.getLogger(__name__)

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
)
init_db()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(
    router,
    prefix=settings.API_PREFIX,
)


@app.get("/", include_in_schema=False)
async def root():
    logger.info("Root endpoint accessed.")
    return {
        "message": f"{settings.APP_NAME} is running successfully."
    }