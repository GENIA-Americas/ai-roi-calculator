"""
Per-org API key authentication.

Each API key maps to exactly one org. A key authenticates a caller as
that org and nothing else. Ownership checks in the router then ensure a
caller can only ever create, read, or list records under their own org.

Keys are read from the API_KEYS env var as "key1:org_one,key2:org_two".
"""
import hmac
import os

from fastapi import Header, HTTPException, status


def _load_api_keys() -> dict[str, str]:
    raw = os.getenv("API_KEYS", "")
    keys: dict[str, str] = {}
    for pair in raw.split(","):
        pair = pair.strip()
        if not pair:
            continue
        key, _, org = pair.partition(":")
        if key and org:
            keys[key] = org
    return keys


_API_KEYS = _load_api_keys()

_UNAUTHORIZED = HTTPException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    detail="Invalid or missing API key",
    headers={"WWW-Authenticate": "X-API-Key"},
)


def get_current_org(x_api_key: str | None = Header(None, alias="X-API-Key")) -> str:
    if x_api_key is None:
        raise _UNAUTHORIZED

    for known_key, org_name in _API_KEYS.items():
        if hmac.compare_digest(x_api_key, known_key):
            return org_name

    raise _UNAUTHORIZED
