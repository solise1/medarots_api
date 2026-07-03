import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession

from app.tests.conftest import get_invalid_write_key_header, get_write_key_header
from app.tests.factories import cleanup_skill, create_skill_and_return_id

BASE_ENDPOINT = "/api/v1/skills"
VALID_PAYLOAD = {
    "name": "Strike",
    "japanese": "なぐる",
}


@pytest.mark.anyio
async def test_get_skills_empty(client: AsyncClient, session: AsyncSession):
    response = await client.get(BASE_ENDPOINT)

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["skills"] == []
    assert data["total"] == 0
    assert data["has_more"] is False


@pytest.mark.anyio
async def test_get_skills_full_page(client: AsyncClient):
    skills = await create_multiple(client, 6)

    limit = 5
    response = await client.get(f"{BASE_ENDPOINT}?limit={limit}")

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["skills"] == skills[:-1]
    assert data["total"] == 6
    assert data["limit"] == limit
    assert data["has_more"] is True


@pytest.mark.anyio
async def test_get_skill_success(client: AsyncClient, session: AsyncSession):
    id = await create_skill_and_return_id(session)
    response = await client.get(f"{BASE_ENDPOINT}/{id}")

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["name"] == VALID_PAYLOAD["name"]
    assert data["japanese"] == VALID_PAYLOAD["japanese"]
    assert "id" in data

    await cleanup_skill(session)


@pytest.mark.anyio
async def test_get_skill_not_found(client: AsyncClient):
    response = await client.get(f"{BASE_ENDPOINT}/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Skill not found"


@pytest.mark.anyio
async def test_create_skill_success(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.post(BASE_ENDPOINT, json=VALID_PAYLOAD, headers=headers)

    assert response.status_code == 201

    data = response.json()
    assert data["name"] == VALID_PAYLOAD["name"]
    assert data["japanese"] == VALID_PAYLOAD["japanese"]
    assert "id" in data


@pytest.mark.anyio
async def test_create_skill_failed_invalid_api_key(client: AsyncClient):
    headers = get_invalid_write_key_header()
    response = await client.post(BASE_ENDPOINT, json=VALID_PAYLOAD, headers=headers)

    assert response.status_code == 401
    assert response.json()["detail"] == "Missing or invalid API key"


@pytest.mark.anyio
async def test_update_skill_success(client: AsyncClient, session: AsyncSession):
    id = await create_skill_and_return_id(session)
    headers = get_write_key_header()
    response = await client.patch(
        f"{BASE_ENDPOINT}/{id}", json=VALID_PAYLOAD, headers=headers
    )

    assert response.status_code == 200

    data = response.json()
    assert data["name"] == VALID_PAYLOAD["name"]
    assert data["japanese"] == VALID_PAYLOAD["japanese"]
    assert data["id"] == id

    await cleanup_skill(session)


@pytest.mark.anyio
async def test_update_skill_not_found(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.patch(
        f"{BASE_ENDPOINT}/999", json=VALID_PAYLOAD, headers=headers
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Skill not found"


@pytest.mark.anyio
async def test_update_skill_failed_invalid_api_key(
    client: AsyncClient, session: AsyncSession
):
    id = await create_skill_and_return_id(session)
    headers = get_invalid_write_key_header()
    response = await client.patch(
        f"{BASE_ENDPOINT}/{id}", json=VALID_PAYLOAD, headers=headers
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Missing or invalid API key"

    await cleanup_skill(session)


@pytest.mark.anyio
async def test_delete_successful(client: AsyncClient, session: AsyncSession):
    id = await create_skill_and_return_id(session)
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/{id}", headers=headers)

    assert response.status_code == 204

    await cleanup_skill(session)


@pytest.mark.anyio
async def test_delete_not_found(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/999", headers=headers)

    assert response.status_code == 404
    assert response.json()["detail"] == "Skill not found"


@pytest.mark.anyio
async def test_delete_invalid_api(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/999", headers=headers)

    assert response.status_code == 404
    assert response.json()["detail"] == "Skill not found"


# Helpers
async def create_multiple(client, n) -> list[dict[str, str | int]]:
    headers = get_write_key_header()
    skills: list[dict[str, str | int]] = []

    for i in range(n):
        json = VALID_PAYLOAD.copy()
        for key, value in json.items():
            if isinstance(value, str):
                json[key] = f"{value}{i}"

        response = await client.post(BASE_ENDPOINT, json=json, headers=headers)
        skill = response.json()

        skills.append(skill)

    return skills
