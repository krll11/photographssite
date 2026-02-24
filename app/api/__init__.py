from fastapi import FastAPI, APIRouter

from .signs.views import router as signs_router

router = APIRouter()
router.include_router(router=signs_router, prefix="/signs")
