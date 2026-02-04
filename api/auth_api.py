from __future__ import annotations

from core.client import APIClient


class AuthAPI:
    def __init__(self, client: APIClient):
        self.client = client

    def register(self, username: str, password: str):
        return self.client.post_json("/auth/register", {"username": username, "password": password})

    def login(self, username: str, password: str):
        data = {"username": username, "password": password}
        return self.client.post_form("/auth/login", data=data)
