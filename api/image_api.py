from __future__ import annotations

from core.client import APIClient


class ImageAPI:
    def __init__(self, client: APIClient):
        self.client = client

    def generate(self, prompt: str, size: str = "512x512"):
        return self.client.post_json("/image/generate", {"prompt": prompt, "size": size})
