from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI

from app.db.session import create_db_and_tables
from app.routers import medarots
from app.auth import validate_write_key

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)

# TODO: replace get_user call with an actual api key validation
app.include_router(medarots.router)

@app.get("/")
def read_root(_: Annotated[bool, Depends(validate_write_key)]):
    return {"status": "ok"}
