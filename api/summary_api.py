from __future__ import annotations

from core.client import APIClient


class SummaryAPI:
    def __init__(self, client: APIClient):
        self.client = client

    def generate(self, text: str, style: str = "concise"):
        return self.client.post_json("/summary/generate", {"text": text, "style": style})
