import pytest

from api.community_api import CommunityAPI
from core.assertor import assert_status, assert_json_keys


@pytest.fixture(scope="module")
def community_api(client):
    return CommunityAPI(client)


@pytest.fixture(scope="module")
def created_post_id(community_api, auth_token, test_data):
    post_data = test_data["community"]["post"]
    resp = community_api.create_post(post_data["title"], post_data["content"], token=auth_token)
    assert_status(resp, 201)
    data = assert_json_keys(resp, ["id", "title", "content", "author_id", "created_at"])
    return data["id"]

@pytest.fixture(scope="module")
def created_reply(community_api, auth_token, created_post_id, test_data):
    reply_content = test_data["community"]["reply"]["content"]
    resp = community_api.create_reply(created_post_id, reply_content, token=auth_token)
    assert_status(resp, 201)
    return resp.json()


def test_create_post_without_auth(community_api, test_data):
    post_data = test_data["community"]["post"]
    resp = community_api.create_post(post_data["title"], post_data["content"], token=None)
    assert_status(resp, 401)

def test_create_post_with_invalid_token(community_api, test_data):
    post_data = test_data["community"]["post"]
    resp = community_api.create_post(post_data["title"], post_data["content"], token="invalid.token.value")
    assert_status(resp, 401)


def test_list_posts(community_api):
    resp = community_api.list_posts()
    assert_status(resp, 200)
    data = resp.json()
    assert isinstance(data, list)


def test_get_post(community_api, created_post_id):
    resp = community_api.get_post(created_post_id)
    assert_status(resp, 200)
    data = assert_json_keys(resp, ["id", "title", "content", "author", "replies"])
    assert data["id"] == created_post_id


def test_get_post_not_found(community_api, test_data):
    resp = community_api.get_post(test_data["community"]["invalid_post_id"])
    assert_status(resp, 404)


def test_create_reply_without_auth(community_api, created_post_id, test_data):
    reply_content = test_data["community"]["reply"]["content"]
    resp = community_api.create_reply(created_post_id, reply_content, token=None)
    assert_status(resp, 401)


def test_create_reply_success(created_reply):
    assert "id" in created_reply
    assert "post_id" in created_reply
    assert "author_id" in created_reply
    assert "content" in created_reply


@pytest.mark.security
def test_create_post_with_malicious_content(community_api, auth_token, test_data):
    post_data = test_data["community"]["post"]
    resp = community_api.create_post(
        post_data["malicious_title"],
        post_data["malicious_content"],
        token=auth_token,
    )
    # 期望后端拒绝恶意输入；如当前未实现，请在安全测试阶段启用 RUN_SECURITY
    assert_status(resp, 400)


def test_post_contains_reply(community_api, created_post_id, created_reply):
    resp = community_api.get_post(created_post_id)
    assert_status(resp, 200)
    data = resp.json()
    replies = data.get("replies", [])
    assert any(r.get("id") == created_reply.get("id") for r in replies)
