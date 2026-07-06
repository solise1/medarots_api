import pytest
from httpx import AsyncClient
from sqlalchemy import delete
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.action import Action
from app.models.attribute import Attribute
from app.models.designer import Designer
from app.models.m2core.action import M2CoreAction
from app.models.m2core.attribute import M2CoreAttribute
from app.models.m2core.medapart_head import M2CoreHead
from app.models.m2core.medarot import M2CoreMedarot
from app.models.m2core.skill import M2CoreSkill
from app.models.medapart import Medapart
from app.models.medarot import Medarot
from app.models.skill import Skill
from app.tests.conftest import get_invalid_write_key_header, get_write_key_header
from app.tests.m2core.factories import (
    _setup_m2core_medapart_dependencies,
    cleanup_m2core_head,
    create_m2core_head_and_return_id,
)
from app.tests.m2core.test_actions import (
    create_multiple as create_multiple_m2core_actions,
)
from app.tests.m2core.test_attributes import (
    create_multiple as create_multiple_m2core_attributes,
)
from app.tests.m2core.test_medarots import (
    create_multiple as create_multiple_m2core_medarots,
)
from app.tests.m2core.test_skills import (
    create_multiple as create_multiple_m2core_skills,
)

BASE_ENDPOINT = "/api/v1/m2core/medaparts/heads"
VALID_PAYLOAD = {
    "ingame_name": "Psycho Missile",
    "part_number": "BAT-11",
    "armor": 35,
    "power": 8,
    "pierce": True,
    "success": 21,
    "uses": 8,
    "medapart_id": 1,
    "m2core_attribute_id": 1,
    "m2core_medarot_id": 1,
    "m2core_skill_id": 1,
    "m2core_action_id": 1,
}


@pytest.mark.anyio
async def test_get_m2core_heads_empty(client: AsyncClient):
    response = await client.get(BASE_ENDPOINT)

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["m2core_heads"] == []
    assert data["total"] == 0
    assert data["has_more"] is False


@pytest.mark.anyio
async def test_get_m2core_heads_full_page(client: AsyncClient, session: AsyncSession):
    m2core_heads = await create_multiple(client, 6, session)

    limit = 5
    response = await client.get(f"{BASE_ENDPOINT}?limit={limit}")

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["m2core_heads"] == m2core_heads[:-1]
    assert data["total"] == 6
    assert data["limit"] == limit
    assert data["has_more"] is True

    await session.execute(delete(M2CoreHead))

    await session.execute(delete(M2CoreAction))
    await session.execute(delete(M2CoreAttribute))
    await session.execute(delete(M2CoreMedarot))
    await session.execute(delete(M2CoreSkill))

    await session.execute(delete(Action))
    await session.execute(delete(Attribute))
    await session.execute(delete(Skill))
    await session.execute(delete(Medapart))
    await session.execute(delete(Medarot))
    await session.execute(delete(Designer))
    await session.commit()


@pytest.mark.anyio
async def test_get_m2core_head_success(client: AsyncClient, session: AsyncSession):
    id = await create_m2core_head_and_return_id(session)
    response = await client.get(f"{BASE_ENDPOINT}/{id}")

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["ingame_name"] == VALID_PAYLOAD["ingame_name"]
    assert data["part_number"] == VALID_PAYLOAD["part_number"]
    assert "id" in data

    await cleanup_m2core_head(session)


@pytest.mark.anyio
async def test_get_m2core_head_not_found(client: AsyncClient):
    response = await client.get(f"{BASE_ENDPOINT}/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "M2CoreHead not found"


@pytest.mark.anyio
async def test_create_m2core_head_success(client: AsyncClient, session: AsyncSession):
    await cleanup_m2core_head(session)

    deps = await _setup_m2core_medapart_dependencies(session)

    json = VALID_PAYLOAD.copy()
    json["medapart_id_id"] = deps["medapart_id"]
    json["m2core_medarot_id"] = deps["m2core_medarot_id"]
    json["m2core_attribute_id"] = deps["m2core_attribute_id"]
    json["m2core_skill_id"] = deps["m2core_skill_id"]
    json["m2core_action_id"] = deps["m2core_action_id"]

    headers = get_write_key_header()
    response = await client.post(BASE_ENDPOINT, json=json, headers=headers)

    assert response.status_code == 201

    data = response.json()
    assert data["ingame_name"] == VALID_PAYLOAD["ingame_name"]
    assert data["part_number"] == VALID_PAYLOAD["part_number"]
    assert "id" in data

    await cleanup_m2core_head(session)


@pytest.mark.anyio
async def test_create_m2core_head_failed_invalid_api_key(client: AsyncClient):
    headers = get_invalid_write_key_header()
    response = await client.post(BASE_ENDPOINT, json=VALID_PAYLOAD, headers=headers)

    assert response.status_code == 401
    assert response.json()["detail"] == "Missing or invalid API key"


@pytest.mark.anyio
async def test_update_m2core_head_success(client: AsyncClient, session: AsyncSession):
    id = await create_m2core_head_and_return_id(session)

    json = VALID_PAYLOAD.copy()

    headers = get_write_key_header()
    response = await client.patch(f"{BASE_ENDPOINT}/{id}", json=json, headers=headers)

    assert response.status_code == 200

    data = response.json()
    assert data["ingame_name"] == json["ingame_name"]
    assert data["part_number"] == json["part_number"]
    assert "id" in data

    await cleanup_m2core_head(session)


@pytest.mark.anyio
async def test_update_m2core_head_not_found(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.patch(
        f"{BASE_ENDPOINT}/999", json=VALID_PAYLOAD, headers=headers
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "M2CoreHead not found"


@pytest.mark.anyio
async def test_update_m2core_head_failed_invalid_api_key(
    client: AsyncClient, session: AsyncSession
):
    id = await create_m2core_head_and_return_id(session)
    headers = get_invalid_write_key_header()
    response = await client.patch(
        f"{BASE_ENDPOINT}/{id}", json=VALID_PAYLOAD, headers=headers
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Missing or invalid API key"

    await cleanup_m2core_head(session)


@pytest.mark.anyio
async def test_delete_successful(client: AsyncClient, session: AsyncSession):
    id = await create_m2core_head_and_return_id(session)
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/{id}", headers=headers)

    assert response.status_code == 204

    await cleanup_m2core_head(session)


@pytest.mark.anyio
async def test_delete_not_found(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/999", headers=headers)

    assert response.status_code == 404
    assert response.json()["detail"] == "M2CoreHead not found"


@pytest.mark.anyio
async def test_delete_invalid_api(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/999", headers=headers)

    assert response.status_code == 404
    assert response.json()["detail"] == "M2CoreHead not found"


# Helpers
async def create_multiple(client, n, session) -> list[dict[str, str | int | None]]:
    headers = get_write_key_header()
    m2core_attributes = await create_multiple_m2core_attributes(client, n)
    m2core_actions = await create_multiple_m2core_actions(client, n)
    m2core_medarots = await create_multiple_m2core_medarots(client, n, session)
    m2core_skills = await create_multiple_m2core_skills(client, n)

    m2core_heads = []

    for i in range(n):
        # base medapart
        base_medapart = {
            "name": "Elect-Missile",
            "japanese": "エレクトミサイル",
            "male": True,
            "medarot_id": m2core_medarots[i]["id"],
            "type": "left_head",
        }

        for key, value in base_medapart.items():
            if isinstance(value, str):
                base_medapart[key] = f"{value}{i}"

        medapart = Medapart(**base_medapart)

        session.add(medapart)
        await session.commit()
        await session.refresh(medapart)

        # m2core_medapart
        json = VALID_PAYLOAD.copy()
        json["medapart_id"] = medapart.id
        json["m2core_attribute_id"] = m2core_attributes[i]["id"]
        json["m2core_action_id"] = m2core_actions[i]["id"]  # ty:ignore
        json["m2core_medarot_id"] = m2core_medarots[i]["id"]  # ty:ignore
        json["m2core_skill_id"] = m2core_skills[i]["id"]  # ty:ignore

        for key, value in json.items():
            if isinstance(value, str):
                json[key] = f"{value}{i}"

        response = await client.post(BASE_ENDPOINT, json=json, headers=headers)
        m2core_head = response.json()

        m2core_heads.append(m2core_head)

    return m2core_heads
