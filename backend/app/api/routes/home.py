# home page functionality

from fastapi import FastAPI, APIRouter

from backend.app.core.logging import get_logger

logger = get_logger()

router = APIRouter(prefix="/home", tags=["home"])

@router.get("/")
def home():
    logger.info("Hello World")
    logger.debug("Hello World")
    logger.error("Hello World")
    logger.warning("Hello World")
    logger.critical("Hello World")

    return {"Hello": "World"}