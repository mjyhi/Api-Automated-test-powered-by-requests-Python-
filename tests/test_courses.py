from api.course_api import CourseAPI
from core.assertor import assert_status


def test_list_courses(client):
    api = CourseAPI(client)
    resp = api.list_courses()
    assert_status(resp, 200)
    data = resp.json()
    assert "courses" in data
    assert isinstance(data["courses"], list)


def test_get_course_valid(client, test_data):
    api = CourseAPI(client)
    for course_id in test_data["course"]["valid_ids"]:
        resp = api.get_course(course_id)
        assert_status(resp, 200)
        data = resp.json()
        assert data.get("id") == course_id


def test_get_course_invalid(client, test_data):
    api = CourseAPI(client)
    resp = api.get_course(test_data["course"]["invalid_id"])
    assert_status(resp, 404)
