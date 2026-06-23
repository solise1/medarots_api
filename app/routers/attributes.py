from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import validate_write_key
from app.db.session import get_session
from app.models.attribute import Attribute
from app.schemas.attribute import (
    AttributeCreate,
    AttributePaginatedList,
    AttributeRead,
    AttributeUpdate,
)
from app.services import attribute_service

router = APIRouter(prefix="/api/v1", tags=["attributes"])
SessionDep = Annotated[AsyncSession, Depends(get_session)]
ValidateWriteKey = Annotated[bool, Depends(validate_write_key)]


@router.get("/attributes", response_model=AttributePaginatedList)
async def read_attributes(
    session: SessionDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
) -> AttributePaginatedList:
    total, attributes = await attribute_service.get_attributes(session, offset, limit)
    has_more = offset + len(attributes) < total
    return AttributePaginatedList(
        attributes=[
            AttributeRead.model_validate(attribute) for attribute in attributes
        ],
        offset=offset,
        limit=limit,
        total=total,
        has_more=has_more,
    )


@router.get("/attributes/{id}", response_model=AttributeRead)
async def read_attribute(id: int, session: SessionDep) -> Attribute:
    attribute = await attribute_service.get_attribute(session, id)

    if attribute is None:
        raise HTTPException(status_code=404, detail="Attribute not found")

    return attribute


@router.post("/attributes", response_model=AttributeRead, status_code=201)
async def create_attribute(
    attribute_create: AttributeCreate, session: SessionDep, _: ValidateWriteKey
) -> Attribute:
    return await attribute_service.create_attribute(session, attribute_create)


@router.patch("/attributes/{id}", response_model=AttributeRead)
async def update_attribute(
    id: int,
    attribute_update: AttributeUpdate,
    session: SessionDep,
    _: ValidateWriteKey,
) -> Attribute:
    attribute = await attribute_service.update_attribute(session, id, attribute_update)

    if attribute is None:
        raise HTTPException(status_code=404, detail="Attribute not found")

    return attribute


@router.delete("/attributes/{id}", status_code=204)
async def delete_attribute(id: int, session: SessionDep, _: ValidateWriteKey) -> None:
    success = await attribute_service.delete_attribute(session, id)

    if not success:
        raise HTTPException(status_code=404, detail="Attribute not found")
