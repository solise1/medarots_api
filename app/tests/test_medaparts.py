import pytest
from httpx import AsyncClient
from sqlalchemy import delete, or_, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.designer import Designer
from app.models.medapart import Medapart
from app.models.medarot import Medarot
from app.tests.conftest import get_invalid_write_key_header, get_write_key_header
from app.tests.factories import (
    cleanup_medapart,
    create_medapart_and_return_id,
    create_medarot_and_return_id,
)
from app.tests.test_medarots import create_multiple as create_multiple_medarots

BASE_ENDPOINT = "/api/v1/medaparts"
VALID_PAYLOAD = {
    "name": "Elect-Missile",
    "japanese": "エレクトミサイル",
    "male": True,
    "medarot_id": 1,
    "type": "left_arm",
}


@pytest.mark.anyio
async def test_get_medaparts_empty(client: AsyncClient):
    response = await client.get(BASE_ENDPOINT)

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["medaparts"] == []
    assert data["total"] == 0
    assert data["has_more"] is False


@pytest.mark.anyio
async def test_get_medaparts_full_page(client: AsyncClient, session: AsyncSession):
    medaparts = await create_multiple(client, 6, session)

    limit = 5
    response = await client.get(f"{BASE_ENDPOINT}?limit={limit}")

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["medaparts"] == medaparts[:-1]
    assert data["total"] == 6
    assert data["limit"] == limit
    assert data["has_more"] is True

    await session.execute(delete(Medapart))
    await session.execute(delete(Medarot))
    await session.execute(delete(Designer))
    await session.commit()


@pytest.mark.anyio
async def test_get_medapart_success(client: AsyncClient, session: AsyncSession):
    id = await create_medapart_and_return_id(session)
    response = await client.get(f"{BASE_ENDPOINT}/{id}")

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["name"] == VALID_PAYLOAD["name"]
    assert data["japanese"] == VALID_PAYLOAD["japanese"]
    assert "id" in data

    await cleanup_medapart(session)


@pytest.mark.anyio
async def test_get_medapart_not_found(client: AsyncClient):
    response = await client.get(f"{BASE_ENDPOINT}/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Medapart not found"


@pytest.mark.anyio
async def test_create_medapart_success(client: AsyncClient, session: AsyncSession):
    medarot_id = await create_medarot_and_return_id(session)

    json = VALID_PAYLOAD.copy()
    json["medarot_id"] = medarot_id

    medapart = await session.scalar(
        select(Medapart).where(
            or_(
                Medapart.name == json["name"],
                Medapart.japanese == json["japanese"],
            )
        )
    )

    if medapart:
        await session.delete(medapart)
        await session.commit()

    headers = get_write_key_header()
    response = await client.post(BASE_ENDPOINT, json=json, headers=headers)

    assert response.status_code == 201

    data = response.json()
    assert data["name"] == json["name"]
    assert data["japanese"] == json["japanese"]
    assert "id" in data

    await cleanup_medapart(session)


@pytest.mark.anyio
async def test_create_medapart_failed_invalid_api_key(client: AsyncClient):
    headers = get_invalid_write_key_header()
    response = await client.post(BASE_ENDPOINT, json=VALID_PAYLOAD, headers=headers)

    assert response.status_code == 401
    assert response.json()["detail"] == "Missing or invalid API key"


@pytest.mark.anyio
async def test_update_medapart_success(client: AsyncClient, session: AsyncSession):
    id = await create_medapart_and_return_id(session)

    json = VALID_PAYLOAD.copy()
    del json["medarot_id"]

    headers = get_write_key_header()
    response = await client.patch(f"{BASE_ENDPOINT}/{id}", json=json, headers=headers)

    assert response.status_code == 200

    data = response.json()
    assert data["name"] == VALID_PAYLOAD["name"]
    assert data["japanese"] == VALID_PAYLOAD["japanese"]
    assert data["id"] == id

    await cleanup_medapart(session)


@pytest.mark.anyio
async def test_update_medapart_not_found(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.patch(
        f"{BASE_ENDPOINT}/999", json=VALID_PAYLOAD, headers=headers
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Medapart not found"


@pytest.mark.anyio
async def test_update_medapart_failed_invalid_api_key(
    client: AsyncClient, session: AsyncSession
):
    id = await create_medapart_and_return_id(session)
    headers = get_invalid_write_key_header()
    response = await client.patch(
        f"{BASE_ENDPOINT}/{id}", json=VALID_PAYLOAD, headers=headers
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Missing or invalid API key"

    await cleanup_medapart(session)


@pytest.mark.anyio
async def test_delete_successful(client: AsyncClient, session: AsyncSession):
    id = await create_medapart_and_return_id(session)
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/{id}", headers=headers)

    assert response.status_code == 204

    await cleanup_medapart(session)


@pytest.mark.anyio
async def test_delete_not_found(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/999", headers=headers)

    assert response.status_code == 404
    assert response.json()["detail"] == "Medapart not found"


@pytest.mark.anyio
async def test_delete_invalid_api(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/999", headers=headers)

    assert response.status_code == 404
    assert response.json()["detail"] == "Medapart not found"


# Helpers
async def create_multiple(client, n, session) -> list[dict[str, str | int | bool]]:
    headers = get_write_key_header()
    medaparts: list[dict[str, str | int | bool]] = []
    medarots = await create_multiple_medarots(client, n, session)

    for i in range(n):
        json = VALID_PAYLOAD.copy()
        json["medarot_id"] = medarots[i]["id"]
        for key, value in json.items():
            if isinstance(value, str) and value != "left_arm":
                json[key] = f"{value}{i}"

        response = await client.post(BASE_ENDPOINT, json=json, headers=headers)
        medapart = response.json()

        medaparts.append(medapart)

    return medaparts
