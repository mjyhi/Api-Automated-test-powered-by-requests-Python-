"""通用断言封装。"""

from __future__ import annotations

from typing import Iterable, Any

import requests


def assert_status(resp: requests.Response, expected: int) -> None:
    assert resp.status_code == expected, f"Expected {expected}, got {resp.status_code}, body={_safe_text(resp)}"


def assert_json_keys(resp: requests.Response, keys: Iterable[str]) -> dict:
    data = _safe_json(resp)
    for key in keys:
        assert key in data, f"Missing key '{key}' in response: {data}"
    return data


def assert_json_value(resp: requests.Response, key: str, expected: Any) -> dict:
    data = _safe_json(resp)
    assert data.get(key) == expected, f"Expected {key}={expected}, got {data.get(key)}"
    return data


def _safe_json(resp: requests.Response) -> dict:
    try:
        return resp.json()
    except Exception:
        raise AssertionError(f"Response is not JSON. status={resp.status_code}, body={_safe_text(resp)}")


def _safe_text(resp: requests.Response) -> str:
    try:
        return resp.text
    except Exception:
        return "<no body>"
