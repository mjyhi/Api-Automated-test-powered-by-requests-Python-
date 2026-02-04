"""API 测试配置读取（支持环境变量覆盖）。"""

import configparser
import os
from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class Config:
    base_url: str
    request_timeout: int
    log_level: str
    log_file: str
    db_url: str


_DEF_CONFIG_PATH = os.path.join(
    os.path.dirname(os.path.dirname(__file__)), "config", "config.ini"
)


def load_config(path: Optional[str] = None) -> Config:
    config_path = path or _DEF_CONFIG_PATH
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Config file not found: {config_path}")

    parser = configparser.ConfigParser()
    parser.read(config_path, encoding="utf-8")

    base_url = parser.get("server", "base_url", fallback="http://127.0.0.1:8000")
    request_timeout = parser.getint("timeouts", "request_timeout", fallback=15)
    log_level = parser.get("logging", "level", fallback="INFO")
    log_file = parser.get("logging", "file", fallback="logs/api_tests.log")
    db_url = parser.get("database", "db_url", fallback="")

    # 环境变量覆盖
    env_base_url = os.getenv("API_BASE_URL")
    env_timeout = os.getenv("API_TIMEOUT")
    env_log_level = os.getenv("API_LOG_LEVEL")
    env_log_file = os.getenv("API_LOG_FILE")
    env_db_url = os.getenv("DB_URL")

    if env_base_url:
        base_url = env_base_url
    if env_timeout:
        request_timeout = int(env_timeout)
    if env_log_level:
        log_level = env_log_level
    if env_log_file:
        log_file = env_log_file
    if env_db_url:
        db_url = env_db_url

    return Config(
        base_url=base_url.rstrip("/"),
        request_timeout=request_timeout,
        log_level=log_level,
        log_file=log_file,
        db_url=db_url,
    )
