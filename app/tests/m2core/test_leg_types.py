import pytest
from httpx import AsyncClient
from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.leg_type import LegType
from app.models.m2core.leg_type import M2CoreLegType
from app.tests.conftest import get_invalid_write_key_header, get_write_key_header
from app.tests.factories import cleanup_leg_type, create_leg_type_and_return_id
from app.tests.m2core.factories import (
    cleanup_m2core_leg_type,
    create_m2core_leg_type_and_return_id,
)
from app.tests.test_leg_types import create_multiple as create_multiple_base_leg_types

# Now when you insert/query, you'll see the exact SQL and parameters
BASE_ENDPOINT = "/api/v1/m2core/leg_types"
VALID_PAYLOAD = {
    "ingame_name": "Air",
    "description": 'Best when battling in "Plains" & "Desert" fields.',
    "leg_type_id": 1,
}


@pytest.mark.anyio
async def test_get_leg_types_empty(client: AsyncClient):
    response = await client.get(BASE_ENDPOINT)

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["m2core_leg_types"] == []
    assert data["total"] == 0
    assert data["has_more"] is False


@pytest.mark.anyio
async def test_get_leg_types_full_page(client: AsyncClient, session: AsyncSession):
    leg_types = await create_multiple(client, 6)

    limit = 5
    response = await client.get(f"{BASE_ENDPOINT}?limit={limit}")

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["m2core_leg_types"] == leg_types[:-1]
    assert data["total"] == 6
    assert data["limit"] == limit
    assert data["has_more"] is True

    await session.execute(delete(M2CoreLegType))
    await session.execute(delete(LegType))
    await session.commit()


@pytest.mark.anyio
async def test_get_leg_type_success(client: AsyncClient, session: AsyncSession):
    id = await create_m2core_leg_type_and_return_id(session)
    response = await client.get(f"{BASE_ENDPOINT}/{id}")

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["ingame_name"] == VALID_PAYLOAD["ingame_name"]
    assert data["description"] == VALID_PAYLOAD["description"]
    assert "id" in data

    await cleanup_m2core_leg_type(session)


@pytest.mark.anyio
async def test_get_leg_type_not_found(client: AsyncClient):
    response = await client.get(f"{BASE_ENDPOINT}/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "M2CoreLegType not found"


@pytest.mark.anyio
async def test_create_leg_type_success(client: AsyncClient, session: AsyncSession):
    leg_type_id = await create_leg_type_and_return_id(session)

    json = VALID_PAYLOAD.copy()
    json["leg_type_id"] = leg_type_id

    leg_type = await session.scalar(
        select(M2CoreLegType).where(
            M2CoreLegType.ingame_name == json["ingame_name"],
        )
    )

    if leg_type:
        await session.delete(leg_type)
        await session.commit()

    headers = get_write_key_header()
    response = await client.post(BASE_ENDPOINT, json=json, headers=headers)

    assert response.status_code == 201

    data = response.json()
    assert data["ingame_name"] == VALID_PAYLOAD["ingame_name"]
    assert data["description"] == VALID_PAYLOAD["description"]
    assert "id" in data

    await cleanup_m2core_leg_type(session)
    await cleanup_leg_type(session)


@pytest.mark.anyio
async def test_create_leg_type_failed_invalid_api_key(client: AsyncClient):
    headers = get_invalid_write_key_header()
    response = await client.post(BASE_ENDPOINT, json=VALID_PAYLOAD, headers=headers)

    assert response.status_code == 401
    assert response.json()["detail"] == "Missing or invalid API key"


@pytest.mark.anyio
async def test_update_leg_type_success(client: AsyncClient, session: AsyncSession):
    id = await create_m2core_leg_type_and_return_id(session)

    json = VALID_PAYLOAD.copy()
    del json["leg_type_id"]

    headers = get_write_key_header()
    response = await client.patch(f"{BASE_ENDPOINT}/{id}", json=json, headers=headers)

    assert response.status_code == 200

    data = response.json()
    assert data["ingame_name"] == VALID_PAYLOAD["ingame_name"]
    assert data["description"] == VALID_PAYLOAD["description"]
    assert "id" in data

    await cleanup_m2core_leg_type(session)


@pytest.mark.anyio
async def test_update_leg_type_not_found(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.patch(
        f"{BASE_ENDPOINT}/999", json=VALID_PAYLOAD, headers=headers
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "M2CoreLegType not found"


@pytest.mark.anyio
async def test_update_leg_type_failed_invalid_api_key(
    client: AsyncClient, session: AsyncSession
):
    id = await create_m2core_leg_type_and_return_id(session)
    headers = get_invalid_write_key_header()
    response = await client.patch(
        f"{BASE_ENDPOINT}/{id}", json=VALID_PAYLOAD, headers=headers
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Missing or invalid API key"

    await cleanup_m2core_leg_type(session)


@pytest.mark.anyio
async def test_delete_successful(client: AsyncClient, session: AsyncSession):
    id = await create_m2core_leg_type_and_return_id(session)
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/{id}", headers=headers)

    assert response.status_code == 204

    await cleanup_m2core_leg_type(session)


@pytest.mark.anyio
async def test_delete_not_found(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/999", headers=headers)

    assert response.status_code == 404
    assert response.json()["detail"] == "M2CoreLegType not found"


@pytest.mark.anyio
async def test_delete_invalid_api(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/999", headers=headers)

    assert response.status_code == 404
    assert response.json()["detail"] == "M2CoreLegType not found"


# Helpers
async def create_multiple(client, n) -> list[dict[str, str | int]]:
    headers = get_write_key_header()
    leg_types = await create_multiple_base_leg_types(client, n)
    m2core_leg_types: list[dict[str, str | int]] = []

    for i in range(n):
        json = VALID_PAYLOAD.copy()
        json["leg_type_id"] = leg_types[i]["id"]

        for key, value in json.items():
            if isinstance(value, str):
                json[key] = f"{value}{i}"

        response = await client.post(BASE_ENDPOINT, json=json, headers=headers)
        m2core_leg_type = response.json()

        m2core_leg_types.append(m2core_leg_type)

    return m2core_leg_types
