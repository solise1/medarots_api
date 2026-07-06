from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import validate_write_key
from app.db.session import get_session
from app.models.m2core.medapart_head import M2CoreHead
from app.schemas.attribution import OriginalAttribution, ResponseWithAttribution
from app.schemas.m2core.medapart_head import (
    M2CoreHeadCreate,
    M2CoreHeadData,
    M2CoreHeadDetail,
    M2CoreHeadPaginatedList,
    M2CoreHeadRead,
    M2CoreHeadUpdate,
)
from app.schemas.medapart import MedapartRead
from app.services.m2core import medapart_head_service
from app.services.m2core.internal_dependencies import DependencyNotFoundError

router = APIRouter(prefix="/api/v1/m2core", tags=["m2core_medapart_heads"])
SessionDep = Annotated[AsyncSession, Depends(get_session)]
ValidateWriteKey = Annotated[bool, Depends(validate_write_key)]


@router.get("/medaparts/heads")
async def read_heads(
    session: SessionDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
) -> ResponseWithAttribution[M2CoreHeadPaginatedList]:
    total, heads = await medapart_head_service.get_heads(session, offset, limit)
    has_more = offset + len(heads) < total

    paginated_list = M2CoreHeadPaginatedList(
        m2core_heads=[M2CoreHeadRead.model_validate(head) for head in heads],
        offset=offset,
        limit=limit,
        total=total,
        has_more=has_more,
    )
    attribution = get_attribution()
    return ResponseWithAttribution(data=paginated_list, attributions=[attribution])


@router.get("/medaparts/heads/{id}")
async def read_head(
    id: int, session: SessionDep, detail: bool = False
) -> ResponseWithAttribution[M2CoreHeadRead | M2CoreHeadDetail]:
    if detail:
        head = await read_head_detail(id, session)
    else:
        head = await read_head_lean(id, session)

    if head is None:
        raise HTTPException(status_code=404, detail="M2CoreHead not found")

    attribution = get_attribution()
    return ResponseWithAttribution(data=head, attributions=[attribution])


@router.post("/medaparts/heads", response_model=M2CoreHeadRead, status_code=201)
async def create_head(
    head_create: M2CoreHeadCreate, session: SessionDep, _: ValidateWriteKey
) -> M2CoreHead:
    try:
        return await medapart_head_service.create_head(session, head_create)
    except DependencyNotFoundError:
        raise HTTPException(
            status_code=404, detail="Medarot not found with the id or name provided"
        )


@router.patch("/medaparts/heads/{id}", response_model=M2CoreHeadRead)
async def update_head(
    id: int,
    head_update: M2CoreHeadUpdate,
    session: SessionDep,
    _: ValidateWriteKey,
) -> M2CoreHead:
    head = await medapart_head_service.update_head(session, id, head_update)

    if head is None:
        raise HTTPException(status_code=404, detail="M2CoreHead not found")

    return head


@router.delete("/medaparts/heads/{id}", status_code=204)
async def delete_head(id: int, session: SessionDep, _: ValidateWriteKey) -> None:
    success = await medapart_head_service.delete_head(session, id)

    if not success:
        raise HTTPException(status_code=404, detail="M2CoreHead not found")


# Helpers
def get_attribution():
    return OriginalAttribution()


async def read_head_detail(id: int, session: SessionDep) -> M2CoreHeadDetail | None:
    head = await medapart_head_service.get_head_with_detail(session, id)

    if head is None:
        return

    m2core = M2CoreHeadData.model_validate(head)
    general = MedapartRead.model_validate(head.medapart)

    return M2CoreHeadDetail(m2core_head_data=m2core, general_medapart_data=general)


async def read_head_lean(id: int, session: SessionDep) -> M2CoreHeadRead | None:
    head = await medapart_head_service.get_head(session, id)

    if head is None:
        return

    return M2CoreHeadRead.model_validate(head)
