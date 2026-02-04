"""测试数据加载工具（YAML/JSON）。"""

import json
from typing import Any

import yaml


def load_yaml(path: str) -> Any:
    with open(path, "r", encoding="utf-8") as file:
        return yaml.safe_load(file)


def load_json(path: str) -> Any:
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)
