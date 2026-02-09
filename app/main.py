from fastapi import FastAPI
from pydantic import BaseModel
from users.views import router as users_router

import uvicorn
app = FastAPI()
app.include_router(users_router)

@app.get("/")
def hello():
    return {"Hello"}

@app.get("/services/")
def get_service(service_name: str):
    return {"service_name": service_name}

if __name__ == '__main__':
    uvicorn.run("main:app", reload=True)