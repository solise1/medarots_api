from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.db.session import engine
from app.routers import medarots


@asynccontextmanager
async def lifespan(_app: FastAPI):
    yield
    await engine.dispose()


app = FastAPI(lifespan=lifespan)
app.include_router(medarots.router)


@app.get("/")
def read_root():
    return {"status": "ok"}
