# home page functionality

from fastapi import FastAPI, APIRouter

router = APIRouter(prefix="/home", tags=["home"])

@router.get("/")
def home():
    return {"Hello": "World"}