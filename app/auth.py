import secrets

from fastapi import HTTPException, Security
from fastapi.security import APIKeyHeader

from app.config import get_settings

api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)


async def validate_write_key(api_key_header: str = Security(api_key_header)) -> bool:
    key = get_settings().write_key
    if key is None:
        raise HTTPException(status_code=403, detail="API is read only")
    if api_key_header and secrets.compare_digest(api_key_header, key):
        return True
    raise HTTPException(status_code=401, detail="Missing or invalid API key")
