from __future__ import annotations

from typing import Optional

from core.client import APIClient


class UsersAPI:
    def __init__(self, client: APIClient):
        self.client = client

    def register(self, username: str, email: Optional[str] = None):
        payload = {"username": username}
        if email is not None:
            payload["email"] = email
        return self.client.post_json("/users/register", payload)
