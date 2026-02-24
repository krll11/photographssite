from contextlib import asynccontextmanager
from fastapi import FastAPI
from pydantic import BaseModel
from users.views import router as users_router
from core.models import Base, db_helper
from api import router as router_v1
from core.config import settings

import uvicorn


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with db_helper.engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield


app = FastAPI(lifespan=lifespan)
app.include_router(router=router_v1, prefix=settings.api_v1_prefix)
app.include_router(users_router)


@app.get("/")
def hello():
    return {"Hello"}


@app.get("/services/")
def get_service(service_name: str):
    return {"service_name": service_name}


if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)
