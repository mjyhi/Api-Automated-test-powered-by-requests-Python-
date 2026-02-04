from __future__ import annotations

from core.client import APIClient


class CourseAPI:
    def __init__(self, client: APIClient):
        self.client = client

    def list_courses(self):
        return self.client.get("/courses/")

    def get_course(self, course_id: int):
        return self.client.get(f"/courses/{course_id}")
