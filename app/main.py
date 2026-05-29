from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.db.session import create_db_and_tables
from app.routers import medarots


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)

app.include_router(medarots.router)

# TODO change root obvs lol
@app.get("/")
def read_root():
    return {"Hello": "Medafighters"}
