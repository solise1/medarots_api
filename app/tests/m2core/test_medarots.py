import pytest
from httpx import AsyncClient
from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.designer import Designer
from app.models.m2core.medarot import M2CoreMedarot
from app.models.medarot import Medarot
from app.tests.conftest import get_invalid_write_key_header, get_write_key_header
from app.tests.factories import cleanup_medarot, create_medarot_and_return_id
from app.tests.m2core.factories import (
    cleanup_m2core_medarot,
    create_m2core_medarot_and_return_id,
)
from app.tests.test_medarots import create_multiple as create_multiple_base_medarots

BASE_ENDPOINT = "/api/v1/m2core/medarots"
VALID_PAYLOAD = {"ingame_name": "Noctobat", "model_number": "BAT-1", "medarot_id": 1}


@pytest.mark.anyio
async def test_get_medarots_empty(client: AsyncClient):
    response = await client.get(BASE_ENDPOINT)

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["m2core_medarots"] == []
    assert data["total"] == 0
    assert data["has_more"] is False


@pytest.mark.anyio
async def test_get_medarots_full_page(client: AsyncClient, session: AsyncSession):
    medarots = await create_multiple(client, 6, session)

    limit = 5
    response = await client.get(f"{BASE_ENDPOINT}?limit={limit}")

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["m2core_medarots"] == medarots[:-1]
    assert data["total"] == 6
    assert data["limit"] == limit
    assert data["has_more"] is True

    await session.execute(delete(M2CoreMedarot))
    await session.execute(delete(Medarot))
    await session.execute(delete(Designer))
    await session.commit()


@pytest.mark.anyio
async def test_get_medarot_success(client: AsyncClient, session: AsyncSession):
    id = await create_m2core_medarot_and_return_id(session)
    response = await client.get(f"{BASE_ENDPOINT}/{id}")

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["ingame_name"] == VALID_PAYLOAD["ingame_name"]
    assert data["model_number"] == VALID_PAYLOAD["model_number"]
    assert "id" in data

    await cleanup_m2core_medarot(session)


@pytest.mark.anyio
async def test_get_medarot_not_found(client: AsyncClient):
    response = await client.get(f"{BASE_ENDPOINT}/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "M2CoreMedarot not found"


@pytest.mark.anyio
async def test_create_medarot_success(client: AsyncClient, session: AsyncSession):
    medarot_id = await create_medarot_and_return_id(session)

    json = VALID_PAYLOAD.copy()
    json["medarot_id"] = medarot_id

    medarot = await session.scalar(
        select(M2CoreMedarot).where(
            M2CoreMedarot.ingame_name == json["ingame_name"],
        )
    )

    if medarot:
        await session.delete(medarot)
        await session.commit()

    headers = get_write_key_header()
    response = await client.post(BASE_ENDPOINT, json=json, headers=headers)

    assert response.status_code == 201

    data = response.json()
    assert data["ingame_name"] == VALID_PAYLOAD["ingame_name"]
    assert data["model_number"] == VALID_PAYLOAD["model_number"]
    assert "id" in data

    await cleanup_m2core_medarot(session)
    await cleanup_medarot(session)


@pytest.mark.anyio
async def test_create_medarot_failed_invalid_api_key(client: AsyncClient):
    headers = get_invalid_write_key_header()
    response = await client.post(BASE_ENDPOINT, json=VALID_PAYLOAD, headers=headers)

    assert response.status_code == 401
    assert response.json()["detail"] == "Missing or invalid API key"


@pytest.mark.anyio
async def test_update_medarot_success(client: AsyncClient, session: AsyncSession):
    id = await create_m2core_medarot_and_return_id(session)

    json = VALID_PAYLOAD.copy()
    del json["medarot_id"]

    headers = get_write_key_header()
    response = await client.patch(f"{BASE_ENDPOINT}/{id}", json=json, headers=headers)

    assert response.status_code == 200

    data = response.json()
    assert data["ingame_name"] == VALID_PAYLOAD["ingame_name"]
    assert data["model_number"] == VALID_PAYLOAD["model_number"]
    assert "id" in data

    await cleanup_m2core_medarot(session)


@pytest.mark.anyio
async def test_update_medarot_not_found(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.patch(
        f"{BASE_ENDPOINT}/999", json=VALID_PAYLOAD, headers=headers
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "M2CoreMedarot not found"


@pytest.mark.anyio
async def test_update_medarot_failed_invalid_api_key(
    client: AsyncClient, session: AsyncSession
):
    id = await create_m2core_medarot_and_return_id(session)
    headers = get_invalid_write_key_header()
    response = await client.patch(
        f"{BASE_ENDPOINT}/{id}", json=VALID_PAYLOAD, headers=headers
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Missing or invalid API key"

    await cleanup_m2core_medarot(session)


@pytest.mark.anyio
async def test_delete_successful(client: AsyncClient, session: AsyncSession):
    id = await create_m2core_medarot_and_return_id(session)
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/{id}", headers=headers)

    assert response.status_code == 204

    await cleanup_m2core_medarot(session)


@pytest.mark.anyio
async def test_delete_not_found(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/999", headers=headers)

    assert response.status_code == 404
    assert response.json()["detail"] == "M2CoreMedarot not found"


@pytest.mark.anyio
async def test_delete_invalid_api(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/999", headers=headers)

    assert response.status_code == 404
    assert response.json()["detail"] == "M2CoreMedarot not found"


# Helpers
async def create_multiple(client, n, session) -> list[dict[str, str | int | None]]:
    headers = get_write_key_header()
    medarots = await create_multiple_base_medarots(client, n, session)
    m2core_medarots = []

    for i in range(n):
        json = VALID_PAYLOAD.copy()
        json["medarot_id"] = medarots[i]["id"]

        for key, value in json.items():
            if isinstance(value, str):
                json[key] = f"{value}{i}"

        response = await client.post(BASE_ENDPOINT, json=json, headers=headers)
        m2core_medarot = response.json()

        m2core_medarots.append(m2core_medarot)

    return m2core_medarots
