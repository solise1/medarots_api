import pytest
from httpx import AsyncClient
from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.attribute import Attribute
from app.models.m2core.attribute import M2CoreAttribute
from app.models.m2core.medal import M2CoreMedal
from app.models.m2core.skill import M2CoreSkill
from app.models.medal import Medal
from app.models.skill import Skill
from app.tests.conftest import get_invalid_write_key_header, get_write_key_header
from app.tests.factories import cleanup_medal, create_medal_and_return_id
from app.tests.m2core.factories import (
    cleanup_m2core_medal,
    create_m2core_medal_and_return_id,
)
from app.tests.m2core.test_attributes import (
    create_multiple as create_multiple_m2core_attributes,
)
from app.tests.m2core.test_skills import (
    create_multiple as create_multiple_m2core_skills,
)
from app.tests.test_medals import create_multiple as create_multiple_base_medals

BASE_ENDPOINT = "/api/v1/m2core/medals"
VALID_PAYLOAD = {
    "ingame_name": "Squid",
    "letter": "I",
    "compatibility_bonus": 7,
    "m2core_attribute_id": 1,
    "m2core_skill_id": 1,
    "medal_id": 1,
}


@pytest.mark.anyio
async def test_get_medals_empty(client: AsyncClient):
    response = await client.get(BASE_ENDPOINT)

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["m2core_medals"] == []
    assert data["total"] == 0
    assert data["has_more"] is False


@pytest.mark.anyio
async def test_get_medals_full_page(client: AsyncClient, session: AsyncSession):
    medals = await create_multiple(client, 6)

    limit = 5
    response = await client.get(f"{BASE_ENDPOINT}?limit={limit}")

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["m2core_medals"] == medals[:-1]
    assert data["total"] == 6
    assert data["limit"] == limit
    assert data["has_more"] is True

    await session.execute(delete(M2CoreMedal))
    await session.execute(delete(Medal))
    await session.execute(delete(M2CoreAttribute))
    await session.execute(delete(Attribute))
    await session.execute(delete(M2CoreSkill))
    await session.execute(delete(Skill))

    await session.commit()


@pytest.mark.anyio
async def test_get_medal_success(client: AsyncClient, session: AsyncSession):
    id = await create_m2core_medal_and_return_id(session)
    response = await client.get(f"{BASE_ENDPOINT}/{id}")

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["ingame_name"] == VALID_PAYLOAD["ingame_name"]
    assert "id" in data

    await cleanup_m2core_medal(session)


@pytest.mark.anyio
async def test_get_medal_not_found(client: AsyncClient):
    response = await client.get(f"{BASE_ENDPOINT}/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "M2CoreMedal not found"


@pytest.mark.anyio
async def test_create_medal_success(client: AsyncClient, session: AsyncSession):
    medal_id = await create_medal_and_return_id(session)

    json = VALID_PAYLOAD.copy()
    json["medal_id"] = medal_id

    medal = await session.scalar(
        select(M2CoreMedal).where(
            M2CoreMedal.ingame_name == json["ingame_name"],
        )
    )

    if medal:
        await session.delete(medal)
        await session.commit()

    headers = get_write_key_header()
    response = await client.post(BASE_ENDPOINT, json=json, headers=headers)

    assert response.status_code == 201

    data = response.json()
    assert data["ingame_name"] == VALID_PAYLOAD["ingame_name"]
    assert "id" in data

    await cleanup_m2core_medal(session)
    await cleanup_medal(session)


@pytest.mark.anyio
async def test_create_medal_failed_invalid_api_key(client: AsyncClient):
    headers = get_invalid_write_key_header()
    response = await client.post(BASE_ENDPOINT, json=VALID_PAYLOAD, headers=headers)

    assert response.status_code == 401
    assert response.json()["detail"] == "Missing or invalid API key"


@pytest.mark.anyio
async def test_update_medal_success(client: AsyncClient, session: AsyncSession):
    id = await create_m2core_medal_and_return_id(session)

    json = VALID_PAYLOAD.copy()
    del json["medal_id"]

    headers = get_write_key_header()
    response = await client.patch(f"{BASE_ENDPOINT}/{id}", json=json, headers=headers)

    assert response.status_code == 200

    data = response.json()
    assert data["ingame_name"] == VALID_PAYLOAD["ingame_name"]
    assert "id" in data

    await cleanup_m2core_medal(session)


@pytest.mark.anyio
async def test_update_medal_not_found(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.patch(
        f"{BASE_ENDPOINT}/999", json=VALID_PAYLOAD, headers=headers
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "M2CoreMedal not found"


@pytest.mark.anyio
async def test_update_medal_failed_invalid_api_key(
    client: AsyncClient, session: AsyncSession
):
    id = await create_m2core_medal_and_return_id(session)
    headers = get_invalid_write_key_header()
    response = await client.patch(
        f"{BASE_ENDPOINT}/{id}", json=VALID_PAYLOAD, headers=headers
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Missing or invalid API key"

    await cleanup_m2core_medal(session)


@pytest.mark.anyio
async def test_delete_successful(client: AsyncClient, session: AsyncSession):
    id = await create_m2core_medal_and_return_id(session)
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/{id}", headers=headers)

    assert response.status_code == 204

    await cleanup_m2core_medal(session)


@pytest.mark.anyio
async def test_delete_not_found(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/999", headers=headers)

    assert response.status_code == 404
    assert response.json()["detail"] == "M2CoreMedal not found"


@pytest.mark.anyio
async def test_delete_invalid_api(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/999", headers=headers)

    assert response.status_code == 404
    assert response.json()["detail"] == "M2CoreMedal not found"


# Helpers
async def create_multiple(client, n) -> list[dict[str, str | int]]:
    headers = get_write_key_header()
    medals = await create_multiple_base_medals(client, n)
    m2core_attributes = await create_multiple_m2core_attributes(client, n)
    m2core_skills = await create_multiple_m2core_skills(client, n)
    m2core_medals: list[dict[str, str | int]] = []

    for i in range(n):
        json = VALID_PAYLOAD.copy()
        json["medal_id"] = medals[i]["id"]
        json["m2core_attribute_id"] = m2core_attributes[i]["id"]
        json["m2core_skill_id"] = m2core_skills[i]["id"]  # ty:ignore

        for key, value in json.items():
            if key == "letter":
                json[key] = "ABCDEF"[i]
            elif isinstance(value, str):
                json[key] = f"{value}{i}"

        response = await client.post(BASE_ENDPOINT, json=json, headers=headers)
        m2core_medal = response.json()

        m2core_medals.append(m2core_medal)

    return m2core_medals
