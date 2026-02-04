from __future__ import annotations

from core.client import APIClient


class AIToolsAPI:
    def __init__(self, client: APIClient):
        self.client = client

    def text_tools(self, query: str):
        return self.client.get("/ai/text-tools", params={"query": query})

    def image_gen(self, prompt: str):
        return self.client.get("/ai/image-gen", params={"prompt": prompt})
