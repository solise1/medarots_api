import pytest
from httpx import AsyncClient
from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.action import Action
from app.models.m2core.action import M2CoreAction
from app.tests.conftest import get_invalid_write_key_header, get_write_key_header
from app.tests.factories import cleanup_action, create_action_and_return_id
from app.tests.m2core.factories import (
    cleanup_m2core_action,
    create_m2core_action_and_return_id,
)
from app.tests.test_actions import create_multiple as create_multiple_base_actions

BASE_ENDPOINT = "/api/v1/m2core/actions"
VALID_PAYLOAD = {
    "ingame_name": "Sword",
    "active_effect": None,
    "passive_effect": None,
    "action_id": 1,
}


@pytest.mark.anyio
async def test_get_actions_empty(client: AsyncClient):
    response = await client.get(BASE_ENDPOINT)

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["m2core_actions"] == []
    assert data["total"] == 0
    assert data["has_more"] is False


@pytest.mark.anyio
async def test_get_actions_full_page(client: AsyncClient, session: AsyncSession):
    actions = await create_multiple(client, 6)

    limit = 5
    response = await client.get(f"{BASE_ENDPOINT}?limit={limit}")

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["m2core_actions"] == actions[:-1]
    assert data["total"] == 6
    assert data["limit"] == limit
    assert data["has_more"] is True

    await session.execute(delete(M2CoreAction))
    await session.execute(delete(Action))
    await session.commit()


@pytest.mark.anyio
async def test_get_action_success(client: AsyncClient, session: AsyncSession):
    id = await create_m2core_action_and_return_id(session)
    response = await client.get(f"{BASE_ENDPOINT}/{id}")

    assert response.status_code == 200

    json = response.json()
    assert "attributions" in json
    data = json["data"]
    assert data["ingame_name"] == VALID_PAYLOAD["ingame_name"]
    assert data["active_effect"] == VALID_PAYLOAD["active_effect"]
    assert data["passive_effect"] == VALID_PAYLOAD["passive_effect"]
    assert "id" in data

    await cleanup_m2core_action(session)


@pytest.mark.anyio
async def test_get_action_not_found(client: AsyncClient):
    response = await client.get(f"{BASE_ENDPOINT}/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "M2CoreAction not found"


@pytest.mark.anyio
async def test_create_action_success(client: AsyncClient, session: AsyncSession):
    action_id = await create_action_and_return_id(session)

    json = VALID_PAYLOAD.copy()
    json["action_id"] = action_id

    action = await session.scalar(
        select(M2CoreAction).where(
            M2CoreAction.ingame_name == json["ingame_name"],
        )
    )

    if action:
        await session.delete(action)
        await session.commit()

    headers = get_write_key_header()
    response = await client.post(BASE_ENDPOINT, json=json, headers=headers)

    assert response.status_code == 201

    data = response.json()
    assert data["ingame_name"] == VALID_PAYLOAD["ingame_name"]
    assert data["active_effect"] == VALID_PAYLOAD["active_effect"]
    assert data["passive_effect"] == VALID_PAYLOAD["passive_effect"]
    assert "id" in data

    await cleanup_m2core_action(session)
    await cleanup_action(session)


@pytest.mark.anyio
async def test_create_action_failed_invalid_api_key(client: AsyncClient):
    headers = get_invalid_write_key_header()
    response = await client.post(BASE_ENDPOINT, json=VALID_PAYLOAD, headers=headers)

    assert response.status_code == 401
    assert response.json()["detail"] == "Missing or invalid API key"


@pytest.mark.anyio
async def test_update_action_success(client: AsyncClient, session: AsyncSession):
    id = await create_m2core_action_and_return_id(session)

    json = VALID_PAYLOAD.copy()
    del json["action_id"]

    headers = get_write_key_header()
    response = await client.patch(f"{BASE_ENDPOINT}/{id}", json=json, headers=headers)

    assert response.status_code == 200

    data = response.json()
    assert data["ingame_name"] == VALID_PAYLOAD["ingame_name"]
    assert data["active_effect"] == VALID_PAYLOAD["active_effect"]
    assert data["passive_effect"] == VALID_PAYLOAD["passive_effect"]
    assert "id" in data

    await cleanup_m2core_action(session)


@pytest.mark.anyio
async def test_update_action_not_found(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.patch(
        f"{BASE_ENDPOINT}/999", json=VALID_PAYLOAD, headers=headers
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "M2CoreAction not found"


@pytest.mark.anyio
async def test_update_action_failed_invalid_api_key(
    client: AsyncClient, session: AsyncSession
):
    id = await create_m2core_action_and_return_id(session)
    headers = get_invalid_write_key_header()
    response = await client.patch(
        f"{BASE_ENDPOINT}/{id}", json=VALID_PAYLOAD, headers=headers
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Missing or invalid API key"

    await cleanup_m2core_action(session)


@pytest.mark.anyio
async def test_delete_successful(client: AsyncClient, session: AsyncSession):
    id = await create_m2core_action_and_return_id(session)
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/{id}", headers=headers)

    assert response.status_code == 204

    await cleanup_m2core_action(session)


@pytest.mark.anyio
async def test_delete_not_found(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/999", headers=headers)

    assert response.status_code == 404
    assert response.json()["detail"] == "M2CoreAction not found"


@pytest.mark.anyio
async def test_delete_invalid_api(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/999", headers=headers)

    assert response.status_code == 404
    assert response.json()["detail"] == "M2CoreAction not found"


# Helpers
async def create_multiple(client, n) -> list[dict[str, str | int | None]]:
    headers = get_write_key_header()
    actions = await create_multiple_base_actions(client, n)
    m2core_actions = []

    for i in range(n):
        json = VALID_PAYLOAD.copy()
        json["action_id"] = actions[i]["id"]

        for key, value in json.items():
            if isinstance(value, str):
                json[key] = f"{value}{i}"

        response = await client.post(BASE_ENDPOINT, json=json, headers=headers)
        m2core_action = response.json()

        m2core_actions.append(m2core_action)

    return m2core_actions
