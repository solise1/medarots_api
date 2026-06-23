import pytest
from httpx import AsyncClient

from app.schemas.action import ActionRead
from app.tests.conftest import get_invalid_write_key_header, get_write_key_header

BASE_ENDPOINT = "/api/v1/actions"
VALID_ACTION_PAYLOAD = {
    "name": "Sword",
    "japanese": "ソード",
}


@pytest.mark.anyio
async def test_get_actions_empty(client: AsyncClient):
    response = await client.get(BASE_ENDPOINT)

    assert response.status_code == 200

    data = response.json()
    assert data["actions"] == []
    assert data["total"] == 0
    assert data["has_more"] is False


@pytest.mark.anyio
async def test_get_actions_full_page(client: AsyncClient):
    actions = await create_multiple(client, 6)

    limit = 5
    response = await client.get(f"{BASE_ENDPOINT}?limit={limit}")

    assert response.status_code == 200

    data = response.json()
    assert data["actions"] == actions[:-1]
    assert data["total"] == 6
    assert data["limit"] == limit
    assert data["has_more"] is True


@pytest.mark.anyio
async def test_get_action_success(client: AsyncClient):
    id = await create_action_and_return_id(client)
    response = await client.get(f"{BASE_ENDPOINT}/{id}")

    assert response.status_code == 200

    data = response.json()
    assert data["name"] == VALID_ACTION_PAYLOAD["name"]
    assert data["japanese"] == VALID_ACTION_PAYLOAD["japanese"]
    assert "id" in data


@pytest.mark.anyio
async def test_get_action_not_found(client: AsyncClient):
    response = await client.get(f"{BASE_ENDPOINT}/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Action not found"


@pytest.mark.anyio
async def test_create_action_success(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.post(
        BASE_ENDPOINT, json=VALID_ACTION_PAYLOAD, headers=headers
    )

    assert response.status_code == 201

    data = response.json()
    assert data["name"] == VALID_ACTION_PAYLOAD["name"]
    assert data["japanese"] == VALID_ACTION_PAYLOAD["japanese"]
    assert "id" in data


@pytest.mark.anyio
async def test_create_action_failed_invalid_api_key(client: AsyncClient):
    headers = get_invalid_write_key_header()
    response = await client.post(
        BASE_ENDPOINT, json=VALID_ACTION_PAYLOAD, headers=headers
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Missing or invalid API key"


@pytest.mark.anyio
async def test_update_action_success(client: AsyncClient):
    id = await create_action_and_return_id(client)
    headers = get_write_key_header()
    response = await client.patch(
        f"{BASE_ENDPOINT}/{id}", json=VALID_ACTION_PAYLOAD, headers=headers
    )

    assert response.status_code == 200

    data = response.json()
    assert data["name"] == VALID_ACTION_PAYLOAD["name"]
    assert data["japanese"] == VALID_ACTION_PAYLOAD["japanese"]
    assert data["id"] == id


@pytest.mark.anyio
async def test_update_action_not_found(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.patch(
        f"{BASE_ENDPOINT}/999", json=VALID_ACTION_PAYLOAD, headers=headers
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Action not found"


@pytest.mark.anyio
async def test_update_action_failed_invalid_api_key(client: AsyncClient):
    id = await create_action_and_return_id(client)
    headers = get_invalid_write_key_header()
    response = await client.patch(
        f"{BASE_ENDPOINT}/{id}", json=VALID_ACTION_PAYLOAD, headers=headers
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Missing or invalid API key"


@pytest.mark.anyio
async def test_delete_successful(client: AsyncClient):
    id = await create_action_and_return_id(client)
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/{id}", headers=headers)

    assert response.status_code == 204


@pytest.mark.anyio
async def test_delete_not_found(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/999", headers=headers)

    assert response.status_code == 404
    assert response.json()["detail"] == "Action not found"


@pytest.mark.anyio
async def test_delete_invalid_api(client: AsyncClient):
    headers = get_write_key_header()
    response = await client.delete(f"{BASE_ENDPOINT}/999", headers=headers)

    assert response.status_code == 404
    assert response.json()["detail"] == "Action not found"


# Helpers
async def create_action_and_return_id(client, i: int | None = None) -> int:
    headers = get_write_key_header()
    action = await client.post(
        BASE_ENDPOINT, json=VALID_ACTION_PAYLOAD, headers=headers
    )
    return action.json()["id"]


async def create_multiple(client, n) -> list[ActionRead]:
    headers = get_write_key_header()
    actions = []

    for i in range(n):
        json = VALID_ACTION_PAYLOAD.copy()
        for key, value in json.items():
            json[key] = f"{value}{i}"

        response = await client.post(BASE_ENDPOINT, json=json, headers=headers)
        action = response.json()

        actions.append(action)

    return actions
