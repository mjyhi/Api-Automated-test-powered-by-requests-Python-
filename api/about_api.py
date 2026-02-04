from __future__ import annotations

from core.client import APIClient


class AboutAPI:
    def __init__(self, client: APIClient):
        self.client = client

    def get_about(self):
        return self.client.get("/about/")
