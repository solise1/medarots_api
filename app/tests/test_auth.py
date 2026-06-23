import os

import pytest
from httpx import AsyncClient

from app.config import get_settings
from app.tests.conftest import (
    get_invalid_write_key_header,
    get_write_key_header,
)
from app.tests.test_actions import BASE_ENDPOINT, VALID_ACTION_PAYLOAD

"""
Simple tests to verify the write api key works as intended in different scenarios.
That way other endpoints can just test one success and one failure instead of all.
"""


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
async def test_create_action_failed_no_api_key(client: AsyncClient):
    response = await client.post(BASE_ENDPOINT, json=VALID_ACTION_PAYLOAD)

    assert response.status_code == 401
    assert response.json()["detail"] == "Missing or invalid API key"


@pytest.mark.anyio
async def test_create_action_failed_invalid_api_key(client: AsyncClient):
    headers = get_invalid_write_key_header()

    response = await client.post(
        BASE_ENDPOINT, json=VALID_ACTION_PAYLOAD, headers=headers
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Missing or invalid API key"


@pytest.mark.anyio
async def test_create_action_failed_read_only(client: AsyncClient):
    mark_as_read_only()

    # Not providing api key in headers
    response = await client.post(BASE_ENDPOINT, json=VALID_ACTION_PAYLOAD)

    assert response.status_code == 403
    assert response.json()["detail"] == "API is read only"

    # Providing key in headers
    headers = {"X-API-Key": "some key"}
    response = await client.post(
        BASE_ENDPOINT, json=VALID_ACTION_PAYLOAD, headers=headers
    )

    assert response.status_code == 403
    assert response.json()["detail"] == "API is read only"

    reset_write_key()


def mark_as_read_only() -> None:
    del os.environ["WRITE_KEY"]
    get_settings.cache_clear()


def reset_write_key() -> None:
    os.environ["WRITE_KEY"] = "testing"
    get_settings.cache_clear()
