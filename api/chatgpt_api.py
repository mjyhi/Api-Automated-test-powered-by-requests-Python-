from __future__ import annotations

from core.client import APIClient


class ChatGPTAPI:
    def __init__(self, client: APIClient):
        self.client = client

    def chat(self, prompt: str):
        return self.client.post_json("/chatgpt/chat", {"prompt": prompt})
