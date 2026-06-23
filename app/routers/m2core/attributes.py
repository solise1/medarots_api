from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import validate_write_key
from app.db.session import get_session
from app.models.m2core.attribute import M2CoreAttribute
from app.schemas.attribute import AttributeRead
from app.schemas.m2core.attribute import (
    M2CoreAttributeCreate,
    M2CoreAttributeData,
    M2CoreAttributeDetail,
    M2CoreAttributePaginatedList,
    M2CoreAttributeRead,
    M2CoreAttributeUpdate,
)
from app.services.m2core import attribute_service
from app.services.m2core.internal_dependencies import DependencyNotFoundError

router = APIRouter(prefix="/api/v1/m2core", tags=["m2core_attributes"])
SessionDep = Annotated[AsyncSession, Depends(get_session)]
ValidateWriteKey = Annotated[bool, Depends(validate_write_key)]


# Helpers
async def read_attribute_detail(
    id: int, session: SessionDep
) -> M2CoreAttributeDetail | None:
    attribute = await attribute_service.get_attribute_with_detail(session, id)

    if attribute is None:
        return

    m2core = M2CoreAttributeData.model_validate(attribute)
    general = AttributeRead.model_validate(attribute.attribute)

    return M2CoreAttributeDetail(
        m2core_attribute_data=m2core, general_attribute_data=general
    )


async def read_attribute_lean(
    id: int, session: SessionDep
) -> M2CoreAttributeRead | None:
    attribute = await attribute_service.get_attribute(session, id)

    if attribute is None:
        return

    return M2CoreAttributeRead.model_validate(attribute)


# Endpoints
@router.get("/attributes", response_model=M2CoreAttributePaginatedList)
async def read_attributes(
    session: SessionDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
) -> M2CoreAttributePaginatedList:
    total, attributes = await attribute_service.get_attributes(session, offset, limit)
    has_more = offset + len(attributes) < total

    return M2CoreAttributePaginatedList(
        m2core_attributes=[
            M2CoreAttributeRead.model_validate(attribute) for attribute in attributes
        ],
        offset=offset,
        limit=limit,
        total=total,
        has_more=has_more,
    )


@router.get("/attributes/{id}")
async def read_attribute(
    id: int, session: SessionDep, detail: bool = False
) -> M2CoreAttributeRead | M2CoreAttributeDetail:
    if detail:
        attribute = await read_attribute_detail(id, session)
    else:
        attribute = await read_attribute_lean(id, session)

    if attribute is None:
        raise HTTPException(status_code=404, detail="M2CoreAttribute not found")

    return attribute


@router.post("/attributes", response_model=M2CoreAttributeRead, status_code=201)
async def create_attribute(
    attribute_create: M2CoreAttributeCreate, session: SessionDep, _: ValidateWriteKey
) -> M2CoreAttribute:
    try:
        return await attribute_service.create_attribute(session, attribute_create)
    except DependencyNotFoundError:
        raise HTTPException(
            status_code=404, detail="Attribute not found with the id or name provided"
        )


@router.patch("/attributes/{id}", response_model=M2CoreAttributeRead)
async def update_attribute(
    id: int,
    attribute_update: M2CoreAttributeUpdate,
    session: SessionDep,
    _: ValidateWriteKey,
) -> M2CoreAttribute:
    attribute = await attribute_service.update_attribute(session, id, attribute_update)

    if attribute is None:
        raise HTTPException(status_code=404, detail="M2CoreAttribute not found")

    return attribute


@router.delete("/attributes/{id}", status_code=204)
async def delete_attribute(id: int, session: SessionDep, _: ValidateWriteKey) -> None:
    success = await attribute_service.delete_attribute(session, id)

    if not success:
        raise HTTPException(status_code=404, detail="M2CoreAttribute not found")
