import os
import uuid

import pytest

from api.auth_api import AuthAPI
from core.client import APIClient
from utils.config_loader import load_config
from utils.data_loader import load_yaml
from utils.db import DBClient, DBConfig
from utils.logger import setup_logger


def _data_path(filename: str) -> str:
    base = os.path.dirname(os.path.dirname(__file__))
    return os.path.join(base, "data", filename)


@pytest.fixture(scope="session")
def config():
    return load_config()


@pytest.fixture(scope="session")
def logger(config):
    return setup_logger("api-tests", config.log_level, config.log_file)


@pytest.fixture(scope="session")
def client(config, logger):
    return APIClient(base_url=config.base_url, timeout=config.request_timeout, logger=logger)

@pytest.fixture(scope="session")
def db_client(config):
    if not config.db_url:
        return None
    client = DBClient(DBConfig(db_url=config.db_url))
    client.connect()
    yield client
    client.close()

@pytest.fixture(scope="session", autouse=True)
def seed_db(db_client):
    seed_file = os.getenv("DB_SEED_FILE")
    if not seed_file:
        return
    if not db_client:
        pytest.skip("DB_URL not set for DB seeding")
    if not os.path.exists(seed_file):
        raise FileNotFoundError(f"DB_SEED_FILE not found: {seed_file}")

    with open(seed_file, "r", encoding="utf-8") as f:
        sql = f.read()

    for stmt in sql.split(";"):
        if stmt.strip():
            db_client.execute(stmt)


@pytest.fixture(scope="session")
def auth_api(client):
    return AuthAPI(client)


@pytest.fixture(scope="session")
def user_credentials(auth_api):
    auth_data = load_yaml(_data_path("auth.yaml"))
    password = auth_data["passwords"]["valid"]
    username = f"api_user_{uuid.uuid4().hex[:8]}"

    resp = auth_api.register(username=username, password=password)
    assert resp.status_code == 201, f"register failed: {resp.status_code} {resp.text}"
    token = resp.json().get("access_token")
    assert token, "access_token missing in register response"

    return {"username": username, "password": password, "token": token}


@pytest.fixture(scope="session")
def auth_token(user_credentials):
    return user_credentials["token"]


@pytest.fixture(scope="session")
def test_data():
    return {
        "basic": load_yaml(_data_path("basic.yaml")),
        "about": load_yaml(_data_path("about.yaml")),
        "auth": load_yaml(_data_path("auth.yaml")),
        "community": load_yaml(_data_path("community.yaml")),
        "course": load_yaml(_data_path("course.yaml")),
        "users": load_yaml(_data_path("users.yaml")),
    }


def pytest_collection_modifyitems(config, items):
    run_external = os.getenv("RUN_EXTERNAL")
    run_security = os.getenv("RUN_SECURITY")
    cfg = load_config()
    has_db = bool(cfg.db_url)

    if not run_external:
        skip_external = pytest.mark.skip(reason="RUN_EXTERNAL not set")
        for item in items:
            if "external" in item.keywords:
                item.add_marker(skip_external)

    if not run_security:
        skip_security = pytest.mark.skip(reason="RUN_SECURITY not set")
        for item in items:
            if "security" in item.keywords:
                item.add_marker(skip_security)

    if not has_db:
        skip_db = pytest.mark.skip(reason="DB_URL not set")
        for item in items:
            if "db" in item.keywords:
                item.add_marker(skip_db)


def pytest_generate_tests(metafunc):
    if "auth_invalid_case" in metafunc.fixturenames:
        auth_data = load_yaml(_data_path("auth.yaml"))
        cases = auth_data["login_invalid"]
        metafunc.parametrize("auth_invalid_case", cases, ids=[c["name"] for c in cases])
    if "auth_security_case" in metafunc.fixturenames:
        auth_data = load_yaml(_data_path("auth.yaml"))
        cases = auth_data["security"]
        metafunc.parametrize("auth_security_case", cases, ids=[c["name"] for c in cases])
