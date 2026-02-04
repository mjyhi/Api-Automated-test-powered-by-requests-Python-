from __future__ import annotations

from core.client import APIClient


class AudioAPI:
    def __init__(self, client: APIClient):
        self.client = client

    def transcribe(self, file_tuple):
        # file_tuple: (filename, bytes, content_type)
        files = {"file": file_tuple}
        return self.client.post("/audio/transcribe", files=files)
