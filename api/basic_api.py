from __future__ import annotations

from core.client import APIClient


class BasicAPI:
    def __init__(self, client: APIClient):
        self.client = client

    def root(self):
        return self.client.get("/")

    def health(self):
        return self.client.get("/health")
