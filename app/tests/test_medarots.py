import pytest
from httpx import AsyncClient
from sqlalchemy import delete, or_, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.designer import Designer
from app.models.medarot import Medarot
from app.tests.conftest import get_invalid_write_key_header, get_write_key_header
from app.tests.factories import (
    cleanup_medarot,
    create_designer_and_return_id,
    create_medarot_and_return_id,
)

BASE_ENDPOINT = "/api/v1/medarots"
VALID_PAYLOAD = {
    "name": "Gaufbullet",
    "japanese": "ゴーフバレット",
    "male": True,
    "motif": "Bat",
    "description": None,
    "designer_id": 1,
}


@pytest.mark.anyio
async def test_get_medarots_empty(client: AsyncClient):
    response = await client.get(BASE_ENDPOINT)

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["medarots"] == []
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
    assert data["medarots"] == medarots[:-1]
    assert data["total"] == 6
    assert data["limit"] == limit
    assert data["has_more"] is True

    await session.execute(delete(Medarot))
    await session.execute(delete(Designer))
    await session.commit()


@pytest.mark.anyio
async def test_get_medarot_success(client: AsyncClient, session: AsyncSession):
    id = await create_medarot_and_return_id(session)
    response = await client.get(f"{BASE_ENDPOINT}/{id}")

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["name"] == VALID_PAYLOAD["name"]
    assert data["japanese"] == VALID_PAYLOAD["japanese"]
    assert "id" in data

    await cleanup_medarot(session)


@pytest.mark.anyio
async def test_get_medarot_not_found(client: AsyncClient):
    response = await client.get(f"{BASE_ENDPOINT}/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Medarot not found"


@pytest.mark.anyio
async def test_create_medarot_success(client: AsyncClient, session: AsyncSession):
    designer_id = await create_designer_and_return_id(session)

    json = VALID_PAYLOAD.copy()
    json["designer_id"] = designer_id

    medarot = await session.scalar(
        select(Medarot).where(
            or_(
                Medarot.name == json["name"],
                Medarot.japanese == json["japanese"],
            )
        )
    )

    if medarot:
        await session.delete(medarot)
        await session.commit()

    headers = get_write_key_header()
    response = await client.post(BASE_ENDPOINT, json=json, headers=headers)

    assert response.status_code == 201

    data = response.json()
    assert data["name"] == json["name"]
    assert data["japanese"] == json["japanese"]
    assert "id" in data

    await cleanup_medarot(session)


@pytest.mark.anyio
async def test_create_medarot_failed_invalid_api_key(client: AsyncClient):
    headers = get_invalid_write_key_header()
    response = await client.post(BASE_ENDPOINT, json=VALID_PAYLOAD, headers=headers)

    assert response.status_code == 401
    assert response.json()["detail"] == "Missing or invalid API key"


@pytest.mark.anyio
async def test_update_medarot_success(client: AsyncClient, session: AsyncSession):
    id = await create_medarot_and_return_id(session)

    json = VALID_PAYLOAD.copy()
    del json["designer_id"]

    headers = get_write_key_header()
    response = await client.patch(f"{BASE_ENDPOINT}/{id}", json=json, headers=headers)

    assert response.status_code == 200

    data = response.json()
    assert data["name"] == VALID_PAYLOAD["name"]
    assert data["japanese"] == VALID_PAYLOAD["japanese"]
    assert data["id"] == id

    await cleanup_medarot(session)


@pytest.mark.anyio
async def test_update_medarot_not_found(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.patch(
        f"{BASE_ENDPOINT}/999", json=VALID_PAYLOAD, headers=headers
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Medarot not found"


@pytest.mark.anyio
async def test_update_medarot_failed_invalid_api_key(
    client: AsyncClient, session: AsyncSession
):
    id = await create_medarot_and_return_id(session)
    headers = get_invalid_write_key_header()
    response = await client.patch(
        f"{BASE_ENDPOINT}/{id}", json=VALID_PAYLOAD, headers=headers
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Missing or invalid API key"

    await cleanup_medarot(session)


@pytest.mark.anyio
async def test_delete_successful(client: AsyncClient, session: AsyncSession):
    id = await create_medarot_and_return_id(session)
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/{id}", headers=headers)

    assert response.status_code == 204

    await cleanup_medarot(session)


@pytest.mark.anyio
async def test_delete_not_found(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/999", headers=headers)

    assert response.status_code == 404
    assert response.json()["detail"] == "Medarot not found"


@pytest.mark.anyio
async def test_delete_invalid_api(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/999", headers=headers)

    assert response.status_code == 404
    assert response.json()["detail"] == "Medarot not found"


# Helpers
async def create_multiple(client, n, session) -> list[dict[str, str | int | bool]]:
    headers = get_write_key_header()
    medarots = []
    designer_id = await create_designer_and_return_id(session)

    for i in range(n):
        json = VALID_PAYLOAD.copy()
        for key, value in json.items():
            if isinstance(value, str):
                json[key] = f"{value}{i}"
        json["designer_id"] = designer_id

        response = await client.post(BASE_ENDPOINT, json=json, headers=headers)
        medarot = response.json()

        medarots.append(medarot)

    return medarots
