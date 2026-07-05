# group of routes

from fastapi import FastAPI, APIRouter

from .routes import home

api_router = APIRouter()

api_router.include_router(home.router)