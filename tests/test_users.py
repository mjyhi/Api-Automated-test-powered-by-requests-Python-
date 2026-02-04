import uuid

from api.users_api import UsersAPI
from core.assertor import assert_status, assert_json_keys


def test_user_register_success(client, test_data):
    api = UsersAPI(client)
    username = f"user_{uuid.uuid4().hex[:8]}"
    resp = api.register(username=username, email=test_data["users"]["register"]["email"])
    assert_status(resp, 200)
    data = assert_json_keys(resp, ["message", "user"])
    assert data["user"]["username"] == username


def test_user_register_missing_username(client):
    resp = client.post_json("/users/register", {})
    assert_status(resp, 422)
