from contextlib import asynccontextmanager

from fastapi import FastAPI, Request

from app.db.session import engine
from app.routers import (
    actions,
    attributes,
    designers,
    leg_types,
    medals,
    medaparts,
    medarots,
    skills,
)
from app.routers.m2core import actions as m2core_actions
from app.routers.m2core import attributes as m2core_attributes
from app.routers.m2core import leg_types as m2core_leg_types
from app.routers.m2core import medals as m2core_medals
from app.routers.m2core import medapart_arms as m2core_medapart_arms
from app.routers.m2core import medapart_heads as m2core_medapart_heads
from app.routers.m2core import medapart_legs as m2core_medapart_legs
from app.routers.m2core import medarots as m2core_medarots
from app.routers.m2core import skills as m2core_skills


@asynccontextmanager
async def lifespan(_app: FastAPI):
    yield
    await engine.dispose()


app = FastAPI(
    lifespan=lifespan,
    title="Medarots API",
    version="1.0.0",
    license_info={
        "name": "CC BY-NC-SA 3.0",
        "url": "https://creativecommons.org/licenses/by-nc-sa/3.0/deed.en",
    },
)


# License middleware
@app.middleware("http")
async def add_license_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-License"] = "CC BY-NC-SA 3.0"
    response.headers["X-License-URL"] = (
        "https://creativecommons.org/licenses/by-nc-sa/3.0/deed.en"
    )
    return response


# Base Routers
app.include_router(actions.router)
app.include_router(attributes.router)
app.include_router(designers.router)
app.include_router(leg_types.router)
app.include_router(medals.router)
app.include_router(medaparts.router)
app.include_router(medarots.router)
app.include_router(skills.router)

# M2Core
app.include_router(m2core_actions.router)
app.include_router(m2core_attributes.router)
app.include_router(m2core_leg_types.router)
app.include_router(m2core_medals.router)
app.include_router(m2core_medapart_arms.router)
app.include_router(m2core_medapart_heads.router)
app.include_router(m2core_medapart_legs.router)
app.include_router(m2core_medarots.router)
app.include_router(m2core_skills.router)


@app.get("/")
def read_root():
    return {"status": "ok"}
