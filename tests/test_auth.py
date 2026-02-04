import pytest

from api.auth_api import AuthAPI
from core.assertor import assert_status, assert_json_keys


def test_register_duplicate_username(client, user_credentials):
    api = AuthAPI(client)
    resp = api.register(user_credentials["username"], user_credentials["password"])
    assert_status(resp, 400)
    data = resp.json()
    assert data.get("detail") in {"Username already taken", "Username already exists"}


def test_login_success(client, user_credentials):
    api = AuthAPI(client)
    resp = api.login(user_credentials["username"], user_credentials["password"])
    assert_status(resp, 200)
    assert_json_keys(resp, ["access_token"])


def test_login_invalid(client, user_credentials, auth_invalid_case):
    api = AuthAPI(client)
    username = auth_invalid_case.get("username", user_credentials["username"])
    password = auth_invalid_case["password"]
    resp = api.login(username, password)
    assert_status(resp, auth_invalid_case["expected_status"])


def test_login_missing_fields(client):
    # Missing username/password should return 422
    resp = client.post_form("/auth/login", data={})
    assert_status(resp, 422)


@pytest.mark.security
def test_login_security_cases(client, auth_security_case):
    api = AuthAPI(client)
    resp = api.login(auth_security_case["username"], auth_security_case["password"])
    assert_status(resp, auth_security_case["expected_status"])


@pytest.mark.db
def test_register_persisted_in_db(user_credentials, db_client):
    if not db_client:
        pytest.skip("DB_URL not set")
    row = db_client.query_one(
        "SELECT id, username FROM users WHERE username = ?",
        [user_credentials["username"]],
    )
    assert row is not None
