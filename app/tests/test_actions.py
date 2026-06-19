import pytest
from httpx import AsyncClient

BASE_ENDPOINT = "/api/v1/actions"


@pytest.mark.anyio
async def test_get_actions_empty(client: AsyncClient):
    response = await client.get(BASE_ENDPOINT)

    assert response.status_code == 200
    data = response.json()
    assert data["actions"] == []
    assert data["total"] == 0
    assert data["has_more"] is False


@pytest.mark.anyio
async def test_get_actions_not_found(client: AsyncClient):
    response = await client.get(f"{BASE_ENDPOINT}/1")

    assert response.status_code == 404
    assert response.json()["detail"] == "Action not found"
