import secrets

from fastapi import HTTPException, Security
from fastapi.security import APIKeyHeader
from app.config import get_settings

api_key_header = APIKeyHeader(name="X-API-Key")

async def validate_write_key(api_key_header: str = Security(api_key_header)) -> bool:
    if secrets.compare_digest(api_key_header, get_settings().write_key):
        return True
    raise HTTPException(
        status_code=401,
        detail="Missing or invalid API key"
    )
