import os
import secrets

from fastapi import HTTPException, Depends
from fastapi.security import APIKeyHeader

# Read API key from environment variable
API_KEY = os.getenv("STUDENT_API_KEY")

# API key header configuration
api_key_header = APIKeyHeader(
    name="X-API-Key",
    auto_error=False
)


def verify_api_key(api_key: str = Depends(api_key_header)):

    if not API_KEY or not api_key:
        raise HTTPException(
            status_code=401,
            detail="API key is missing or not configured"
        )

    if not secrets.compare_digest(api_key, API_KEY):
        raise HTTPException(
            status_code=401,
            detail="Invalid API Key"
        )

    return api_key