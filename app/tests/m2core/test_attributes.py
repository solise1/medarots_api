import pytest
from httpx import AsyncClient
from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.attribute import Attribute
from app.models.m2core.attribute import M2CoreAttribute
from app.tests.conftest import get_invalid_write_key_header, get_write_key_header
from app.tests.factories import cleanup_attribute, create_attribute_and_return_id
from app.tests.m2core.factories import (
    cleanup_m2core_attribute,
    create_m2core_attribute_and_return_id,
)
from app.tests.test_attributes import create_multiple as create_multiple_base_attributes

BASE_ENDPOINT = "/api/v1/m2core/attributes"
VALID_PAYLOAD = {
    "ingame_name": "Grapple",
    "attribute_id": 1,
}


@pytest.mark.anyio
async def test_get_attributes_empty(client: AsyncClient):
    response = await client.get(BASE_ENDPOINT)

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["m2core_attributes"] == []
    assert data["total"] == 0
    assert data["has_more"] is False


@pytest.mark.anyio
async def test_get_attributes_full_page(client: AsyncClient, session: AsyncSession):
    attributes = await create_multiple(client, 6)

    limit = 5
    response = await client.get(f"{BASE_ENDPOINT}?limit={limit}")

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["m2core_attributes"] == attributes[:-1]
    assert data["total"] == 6
    assert data["limit"] == limit
    assert data["has_more"] is True

    await session.execute(delete(M2CoreAttribute))
    await session.execute(delete(Attribute))
    await session.commit()


@pytest.mark.anyio
async def test_get_attribute_success(client: AsyncClient, session: AsyncSession):
    id = await create_m2core_attribute_and_return_id(session)
    response = await client.get(f"{BASE_ENDPOINT}/{id}")

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["ingame_name"] == VALID_PAYLOAD["ingame_name"]
    assert "id" in data

    await cleanup_m2core_attribute(session)


@pytest.mark.anyio
async def test_get_attribute_not_found(client: AsyncClient):
    response = await client.get(f"{BASE_ENDPOINT}/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "M2CoreAttribute not found"


@pytest.mark.anyio
async def test_create_attribute_success(client: AsyncClient, session: AsyncSession):
    attribute_id = await create_attribute_and_return_id(session)

    json = VALID_PAYLOAD.copy()
    json["attribute_id"] = attribute_id

    attribute = await session.scalar(
        select(M2CoreAttribute).where(
            M2CoreAttribute.ingame_name == json["ingame_name"],
        )
    )

    if attribute:
        await session.delete(attribute)
        await session.commit()

    headers = get_write_key_header()
    response = await client.post(BASE_ENDPOINT, json=json, headers=headers)

    assert response.status_code == 201

    data = response.json()
    assert data["ingame_name"] == VALID_PAYLOAD["ingame_name"]
    assert "id" in data

    await cleanup_m2core_attribute(session)
    await cleanup_attribute(session)


@pytest.mark.anyio
async def test_create_attribute_failed_invalid_api_key(client: AsyncClient):
    headers = get_invalid_write_key_header()
    response = await client.post(BASE_ENDPOINT, json=VALID_PAYLOAD, headers=headers)

    assert response.status_code == 401
    assert response.json()["detail"] == "Missing or invalid API key"


@pytest.mark.anyio
async def test_update_attribute_success(client: AsyncClient, session: AsyncSession):
    id = await create_m2core_attribute_and_return_id(session)

    json = VALID_PAYLOAD.copy()
    del json["attribute_id"]

    headers = get_write_key_header()
    response = await client.patch(f"{BASE_ENDPOINT}/{id}", json=json, headers=headers)

    assert response.status_code == 200

    data = response.json()
    assert data["ingame_name"] == VALID_PAYLOAD["ingame_name"]
    assert "id" in data

    await cleanup_m2core_attribute(session)


@pytest.mark.anyio
async def test_update_attribute_not_found(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.patch(
        f"{BASE_ENDPOINT}/999", json=VALID_PAYLOAD, headers=headers
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "M2CoreAttribute not found"


@pytest.mark.anyio
async def test_update_attribute_failed_invalid_api_key(
    client: AsyncClient, session: AsyncSession
):
    id = await create_m2core_attribute_and_return_id(session)
    headers = get_invalid_write_key_header()
    response = await client.patch(
        f"{BASE_ENDPOINT}/{id}", json=VALID_PAYLOAD, headers=headers
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Missing or invalid API key"

    await cleanup_m2core_attribute(session)


@pytest.mark.anyio
async def test_delete_successful(client: AsyncClient, session: AsyncSession):
    id = await create_m2core_attribute_and_return_id(session)
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/{id}", headers=headers)

    assert response.status_code == 204

    await cleanup_m2core_attribute(session)


@pytest.mark.anyio
async def test_delete_not_found(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/999", headers=headers)

    assert response.status_code == 404
    assert response.json()["detail"] == "M2CoreAttribute not found"


@pytest.mark.anyio
async def test_delete_invalid_api(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/999", headers=headers)

    assert response.status_code == 404
    assert response.json()["detail"] == "M2CoreAttribute not found"


# Helpers
async def create_multiple(client, n) -> list[dict[str, str | int]]:
    headers = get_write_key_header()
    attributes = await create_multiple_base_attributes(client, n)
    m2core_attributes: list[dict[str, str | int]] = []

    for i in range(n):
        json = VALID_PAYLOAD.copy()
        json["attribute_id"] = attributes[i]["id"]

        for key, value in json.items():
            if isinstance(value, str):
                json[key] = f"{value}{i}"

        response = await client.post(BASE_ENDPOINT, json=json, headers=headers)
        m2core_attribute = response.json()

        m2core_attributes.append(m2core_attribute)

    return m2core_attributes
