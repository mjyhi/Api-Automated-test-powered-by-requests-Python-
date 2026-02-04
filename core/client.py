"""requests 客户端封装。"""

from __future__ import annotations

import logging
from typing import Any, Dict, Optional

import requests


class APIClient:
    def __init__(self, base_url: str, timeout: int = 15, logger: Optional[logging.Logger] = None):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.logger = logger or logging.getLogger(__name__)

    def request(self, method: str, path: str, **kwargs: Any) -> requests.Response:
        url = f"{self.base_url}{path}"
        timeout = kwargs.pop("timeout", self.timeout)
        self.logger.info("%s %s", method.upper(), url)
        if self.logger.isEnabledFor(logging.DEBUG):
            self.logger.debug("Request kwargs: %s", {k: v for k, v in kwargs.items() if k != "files"})
        resp = self.session.request(method=method, url=url, timeout=timeout, **kwargs)
        self.logger.info("%s %s -> %s", method.upper(), url, resp.status_code)
        if self.logger.isEnabledFor(logging.DEBUG):
            self.logger.debug("Response body: %s", resp.text[:500])
        return resp

    def get(self, path: str, params: Optional[Dict[str, Any]] = None, **kwargs: Any) -> requests.Response:
        return self.request("GET", path, params=params, **kwargs)

    def post(self, path: str, **kwargs: Any) -> requests.Response:
        return self.request("POST", path, **kwargs)

    def post_json(self, path: str, json: Dict[str, Any], **kwargs: Any) -> requests.Response:
        return self.request("POST", path, json=json, **kwargs)

    def post_form(self, path: str, data: Dict[str, Any], **kwargs: Any) -> requests.Response:
        headers = kwargs.pop("headers", {})
        headers.setdefault("Content-Type", "application/x-www-form-urlencoded")
        return self.request("POST", path, data=data, headers=headers, **kwargs)

    def put_json(self, path: str, json: Dict[str, Any], **kwargs: Any) -> requests.Response:
        return self.request("PUT", path, json=json, **kwargs)

    def delete(self, path: str, **kwargs: Any) -> requests.Response:
        return self.request("DELETE", path, **kwargs)
