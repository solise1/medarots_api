import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession

from app.tests.conftest import get_invalid_write_key_header, get_write_key_header
from app.tests.factories import cleanup_designer, create_designer_and_return_id

BASE_ENDPOINT = "/api/v1/designers"
VALID_PAYLOAD = {
    "name": "Rin Horuma",
    "japanese": "ほるまりん",
    "bio": 'Rin Horuma is a manga artist and designer that is the original creator of the Medarot franchise and the author of the main manga series that ran in Comic BomBom from 1997-2003.\nIn addition to creating the overall concept and setting, he designed most of the characters and Medarots that appear in the series (specifically for Medarot 1-3, DS, 7, Dual, 8, and a handful from the other games).\nFrom 2007-2008, Rin Horuma wrote a short doujinshi series called Meda 2043 under the pseudonym "Horu0rin" (ほる○りん) as an unofficial continuation of the manga.\nWhen Medarot DS was announced in 2009, he became the official president of the in-universe "Medarot Company" and started a blog on the official Medarot website. The blog features posts about Medarot-related news and information on the design process, in addition to posts about his personal projects and everyday life.\nIn 2017 he start doing short humorous strips titled Medarot Tepid that ran in Weekly Medarot Communication.',
}


@pytest.mark.anyio
async def test_get_designers_empty(client: AsyncClient):
    response = await client.get(BASE_ENDPOINT)

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["designers"] == []
    assert data["total"] == 0
    assert data["has_more"] is False


@pytest.mark.anyio
async def test_get_designers_full_page(client: AsyncClient):
    designers = await create_multiple(client, 6)

    limit = 5
    response = await client.get(f"{BASE_ENDPOINT}?limit={limit}")

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["designers"] == designers[:-1]
    assert data["total"] == 6
    assert data["limit"] == limit
    assert data["has_more"] is True


@pytest.mark.anyio
async def test_get_designer_success(client: AsyncClient, session: AsyncSession):
    id = await create_designer_and_return_id(session)
    response = await client.get(f"{BASE_ENDPOINT}/{id}")

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["name"] == VALID_PAYLOAD["name"]
    assert data["japanese"] == VALID_PAYLOAD["japanese"]
    assert "id" in data

    await cleanup_designer(session)


@pytest.mark.anyio
async def test_get_designer_not_found(client: AsyncClient):
    response = await client.get(f"{BASE_ENDPOINT}/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Designer not found"


@pytest.mark.anyio
async def test_create_designer_success(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.post(BASE_ENDPOINT, json=VALID_PAYLOAD, headers=headers)

    assert response.status_code == 201

    data = response.json()
    assert data["name"] == VALID_PAYLOAD["name"]
    assert data["japanese"] == VALID_PAYLOAD["japanese"]
    assert "id" in data


@pytest.mark.anyio
async def test_create_designer_failed_invalid_api_key(client: AsyncClient):
    headers = get_invalid_write_key_header()
    response = await client.post(BASE_ENDPOINT, json=VALID_PAYLOAD, headers=headers)

    assert response.status_code == 401
    assert response.json()["detail"] == "Missing or invalid API key"


@pytest.mark.anyio
async def test_update_designer_success(client: AsyncClient, session: AsyncSession):
    id = await create_designer_and_return_id(session)
    headers = get_write_key_header()
    response = await client.patch(
        f"{BASE_ENDPOINT}/{id}", json=VALID_PAYLOAD, headers=headers
    )

    assert response.status_code == 200

    data = response.json()
    assert data["name"] == VALID_PAYLOAD["name"]
    assert data["japanese"] == VALID_PAYLOAD["japanese"]
    assert data["id"] == id

    await cleanup_designer(session)


@pytest.mark.anyio
async def test_update_designer_not_found(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.patch(
        f"{BASE_ENDPOINT}/999", json=VALID_PAYLOAD, headers=headers
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Designer not found"


@pytest.mark.anyio
async def test_update_designer_failed_invalid_api_key(
    client: AsyncClient, session: AsyncSession
):
    id = await create_designer_and_return_id(session)
    headers = get_invalid_write_key_header()
    response = await client.patch(
        f"{BASE_ENDPOINT}/{id}", json=VALID_PAYLOAD, headers=headers
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Missing or invalid API key"

    await cleanup_designer(session)


@pytest.mark.anyio
async def test_delete_successful(client: AsyncClient, session: AsyncSession):
    id = await create_designer_and_return_id(session)
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/{id}", headers=headers)

    assert response.status_code == 204

    await cleanup_designer(session)


@pytest.mark.anyio
async def test_delete_not_found(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/999", headers=headers)

    assert response.status_code == 404
    assert response.json()["detail"] == "Designer not found"


@pytest.mark.anyio
async def test_delete_invalid_api(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/999", headers=headers)

    assert response.status_code == 404
    assert response.json()["detail"] == "Designer not found"


# Helpers
async def create_multiple(client, n) -> list[dict[str, str | int]]:
    headers = get_write_key_header()
    designers: list[dict[str, str | int]] = []

    for i in range(n):
        json = VALID_PAYLOAD.copy()
        for key, value in json.items():
            if isinstance(value, str):
                json[key] = f"{value}{i}"

        response = await client.post(BASE_ENDPOINT, json=json, headers=headers)
        designer = response.json()

        designers.append(designer)

    return designers
