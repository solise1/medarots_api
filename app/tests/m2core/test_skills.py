import pytest
from httpx import AsyncClient
from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.m2core.skill import M2CoreSkill
from app.models.skill import Skill
from app.tests.conftest import get_invalid_write_key_header, get_write_key_header
from app.tests.factories import cleanup_skill, create_skill_and_return_id
from app.tests.m2core.factories import (
    cleanup_m2core_skill,
    create_m2core_skill_and_return_id,
)
from app.tests.test_skills import create_multiple as create_multiple_base_skills

BASE_ENDPOINT = "/api/v1/m2core/skills"
VALID_PAYLOAD = {
    "ingame_name": "Strike",
    "description": "User can dodge but can't defend during cooldown.",
    "proximity": True,
    "attack": True,
    "skill_id": 1,
}


@pytest.mark.anyio
async def test_get_skills_empty(client: AsyncClient):
    response = await client.get(BASE_ENDPOINT)

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["m2core_skills"] == []
    assert data["total"] == 0
    assert data["has_more"] is False


@pytest.mark.anyio
async def test_get_skills_full_page(client: AsyncClient, session: AsyncSession):
    skills = await create_multiple(client, 6)

    limit = 5
    response = await client.get(f"{BASE_ENDPOINT}?limit={limit}")

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["m2core_skills"] == skills[:-1]
    assert data["total"] == 6
    assert data["limit"] == limit
    assert data["has_more"] is True

    await session.execute(delete(M2CoreSkill))
    await session.execute(delete(Skill))
    await session.commit()


@pytest.mark.anyio
async def test_get_skill_success(client: AsyncClient, session: AsyncSession):
    id = await create_m2core_skill_and_return_id(session)
    response = await client.get(f"{BASE_ENDPOINT}/{id}")

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["ingame_name"] == VALID_PAYLOAD["ingame_name"]
    assert data["description"] == VALID_PAYLOAD["description"]
    assert data["proximity"] == VALID_PAYLOAD["proximity"]
    assert data["attack"] == VALID_PAYLOAD["attack"]
    assert "id" in data

    await cleanup_m2core_skill(session)


@pytest.mark.anyio
async def test_get_skill_not_found(client: AsyncClient):
    response = await client.get(f"{BASE_ENDPOINT}/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "M2CoreSkill not found"


@pytest.mark.anyio
async def test_create_skill_success(client: AsyncClient, session: AsyncSession):
    skill_id = await create_skill_and_return_id(session)

    json = VALID_PAYLOAD.copy()
    json["skill_id"] = skill_id

    skill = await session.scalar(
        select(M2CoreSkill).where(
            M2CoreSkill.ingame_name == json["ingame_name"],
        )
    )

    if skill:
        await session.delete(skill)
        await session.commit()

    headers = get_write_key_header()
    response = await client.post(BASE_ENDPOINT, json=json, headers=headers)

    assert response.status_code == 201

    data = response.json()
    assert data["ingame_name"] == VALID_PAYLOAD["ingame_name"]
    assert data["description"] == VALID_PAYLOAD["description"]
    assert data["proximity"] == VALID_PAYLOAD["proximity"]
    assert data["attack"] == VALID_PAYLOAD["attack"]
    assert "id" in data

    await cleanup_m2core_skill(session)
    await cleanup_skill(session)


@pytest.mark.anyio
async def test_create_skill_failed_invalid_api_key(client: AsyncClient):
    headers = get_invalid_write_key_header()
    response = await client.post(BASE_ENDPOINT, json=VALID_PAYLOAD, headers=headers)

    assert response.status_code == 401
    assert response.json()["detail"] == "Missing or invalid API key"


@pytest.mark.anyio
async def test_update_skill_success(client: AsyncClient, session: AsyncSession):
    id = await create_m2core_skill_and_return_id(session)

    json = VALID_PAYLOAD.copy()
    del json["skill_id"]

    headers = get_write_key_header()
    response = await client.patch(f"{BASE_ENDPOINT}/{id}", json=json, headers=headers)

    assert response.status_code == 200

    data = response.json()
    assert data["ingame_name"] == VALID_PAYLOAD["ingame_name"]
    assert data["description"] == VALID_PAYLOAD["description"]
    assert data["proximity"] == VALID_PAYLOAD["proximity"]
    assert data["attack"] == VALID_PAYLOAD["attack"]
    assert "id" in data

    await cleanup_m2core_skill(session)


@pytest.mark.anyio
async def test_update_skill_not_found(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.patch(
        f"{BASE_ENDPOINT}/999", json=VALID_PAYLOAD, headers=headers
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "M2CoreSkill not found"


@pytest.mark.anyio
async def test_update_skill_failed_invalid_api_key(
    client: AsyncClient, session: AsyncSession
):
    id = await create_m2core_skill_and_return_id(session)
    headers = get_invalid_write_key_header()
    response = await client.patch(
        f"{BASE_ENDPOINT}/{id}", json=VALID_PAYLOAD, headers=headers
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Missing or invalid API key"

    await cleanup_m2core_skill(session)


@pytest.mark.anyio
async def test_delete_successful(client: AsyncClient, session: AsyncSession):
    id = await create_m2core_skill_and_return_id(session)
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/{id}", headers=headers)

    assert response.status_code == 204

    await cleanup_m2core_skill(session)


@pytest.mark.anyio
async def test_delete_not_found(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/999", headers=headers)

    assert response.status_code == 404
    assert response.json()["detail"] == "M2CoreSkill not found"


@pytest.mark.anyio
async def test_delete_invalid_api(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/999", headers=headers)

    assert response.status_code == 404
    assert response.json()["detail"] == "M2CoreSkill not found"


# Helpers
async def create_multiple(client, n) -> list[dict[str, str | int | None]]:
    headers = get_write_key_header()
    skills = await create_multiple_base_skills(client, n)
    m2core_skills = []

    for i in range(n):
        json = VALID_PAYLOAD.copy()
        json["skill_id"] = skills[i]["id"]

        for key, value in json.items():
            if isinstance(value, str):
                json[key] = f"{value}{i}"

        response = await client.post(BASE_ENDPOINT, json=json, headers=headers)
        m2core_skill = response.json()

        m2core_skills.append(m2core_skill)

    return m2core_skills
