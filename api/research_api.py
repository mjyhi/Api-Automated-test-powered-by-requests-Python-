from __future__ import annotations

from core.client import APIClient


class ResearchAPI:
    def __init__(self, client: APIClient):
        self.client = client

    def search(self, q: str):
        return self.client.get("/research/search", params={"q": q})
