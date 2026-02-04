from __future__ import annotations

from typing import Optional

from core.client import APIClient


class CommunityAPI:
    def __init__(self, client: APIClient):
        self.client = client

    def create_post(self, title: str, content: str, token: Optional[str] = None):
        headers = {}
        if token:
            headers["Authorization"] = f"Bearer {token}"
        return self.client.post_json("/community/posts", {"title": title, "content": content}, headers=headers)

    def list_posts(self, skip: int = 0, limit: int = 20):
        return self.client.get("/community/posts", params={"skip": skip, "limit": limit})

    def get_post(self, post_id: int):
        return self.client.get(f"/community/posts/{post_id}")

    def create_reply(self, post_id: int, content: str, token: Optional[str] = None):
        headers = {}
        if token:
            headers["Authorization"] = f"Bearer {token}"
        return self.client.post_json("/community/replies", {"post_id": post_id, "content": content}, headers=headers)
