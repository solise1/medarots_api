import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession

from app.tests.conftest import get_invalid_write_key_header, get_write_key_header
from app.tests.factories import cleanup_attribute, create_attribute_and_return_id

BASE_ENDPOINT = "/api/v1/attributes"
VALID_PAYLOAD = {
    "name": "Fight",
    "japanese": "かくとう",
}


@pytest.mark.anyio
async def test_get_attributes_empty(client: AsyncClient):
    response = await client.get(BASE_ENDPOINT)

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["attributes"] == []
    assert data["total"] == 0
    assert data["has_more"] is False


@pytest.mark.anyio
async def test_get_attributes_full_page(client: AsyncClient):
    attributes = await create_multiple(client, 6)

    limit = 5
    response = await client.get(f"{BASE_ENDPOINT}?limit={limit}")

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["attributes"] == attributes[:-1]
    assert data["total"] == 6
    assert data["limit"] == limit
    assert data["has_more"] is True


@pytest.mark.anyio
async def test_get_attribute_success(client: AsyncClient, session: AsyncSession):
    id = await create_attribute_and_return_id(session)
    response = await client.get(f"{BASE_ENDPOINT}/{id}")

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["name"] == VALID_PAYLOAD["name"]
    assert data["japanese"] == VALID_PAYLOAD["japanese"]
    assert "id" in data

    await cleanup_attribute(session)


@pytest.mark.anyio
async def test_get_attribute_not_found(client: AsyncClient):
    response = await client.get(f"{BASE_ENDPOINT}/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Attribute not found"


@pytest.mark.anyio
async def test_create_attribute_success(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.post(BASE_ENDPOINT, json=VALID_PAYLOAD, headers=headers)

    assert response.status_code == 201

    data = response.json()
    assert data["name"] == VALID_PAYLOAD["name"]
    assert data["japanese"] == VALID_PAYLOAD["japanese"]
    assert "id" in data


@pytest.mark.anyio
async def test_create_attribute_failed_invalid_api_key(client: AsyncClient):
    headers = get_invalid_write_key_header()
    response = await client.post(BASE_ENDPOINT, json=VALID_PAYLOAD, headers=headers)

    assert response.status_code == 401
    assert response.json()["detail"] == "Missing or invalid API key"


@pytest.mark.anyio
async def test_update_attribute_success(client: AsyncClient, session: AsyncSession):
    id = await create_attribute_and_return_id(session)
    headers = get_write_key_header()
    response = await client.patch(
        f"{BASE_ENDPOINT}/{id}", json=VALID_PAYLOAD, headers=headers
    )

    assert response.status_code == 200

    data = response.json()
    assert data["name"] == VALID_PAYLOAD["name"]
    assert data["japanese"] == VALID_PAYLOAD["japanese"]
    assert data["id"] == id

    await cleanup_attribute(session)


@pytest.mark.anyio
async def test_update_attribute_not_found(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.patch(
        f"{BASE_ENDPOINT}/999", json=VALID_PAYLOAD, headers=headers
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Attribute not found"


@pytest.mark.anyio
async def test_update_attribute_failed_invalid_api_key(
    client: AsyncClient, session: AsyncSession
):
    id = await create_attribute_and_return_id(session)
    headers = get_invalid_write_key_header()
    response = await client.patch(
        f"{BASE_ENDPOINT}/{id}", json=VALID_PAYLOAD, headers=headers
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Missing or invalid API key"

    await cleanup_attribute(session)


@pytest.mark.anyio
async def test_delete_successful(client: AsyncClient, session: AsyncSession):
    id = await create_attribute_and_return_id(session)
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/{id}", headers=headers)

    assert response.status_code == 204

    await cleanup_attribute(session)


@pytest.mark.anyio
async def test_delete_not_found(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/999", headers=headers)

    assert response.status_code == 404
    assert response.json()["detail"] == "Attribute not found"


@pytest.mark.anyio
async def test_delete_invalid_api(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/999", headers=headers)

    assert response.status_code == 404
    assert response.json()["detail"] == "Attribute not found"


# Helpers
async def create_multiple(client, n) -> list[dict[str, str | int]]:
    headers = get_write_key_header()
    attributes: list[dict[str, str | int]] = []

    for i in range(n):
        json = VALID_PAYLOAD.copy()
        for key, value in json.items():
            if isinstance(value, str):
                json[key] = f"{value}{i}"

        response = await client.post(BASE_ENDPOINT, json=json, headers=headers)
        attribute = response.json()

        attributes.append(attribute)

    return attributes
