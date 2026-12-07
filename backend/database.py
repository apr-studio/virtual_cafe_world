import os
from pathlib import Path

import psycopg


def load_local_env() -> None:
    env_file = Path(__file__).with_name(".env.local")
    if not env_file.is_file():
        return

    for line in env_file.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue

        key, value = line.split("=", maxsplit=1)
        key = key.strip()
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
            value = value[1:-1]
        if key:
            os.environ.setdefault(key, value)


def get_database_config() -> dict[str, str | int]:
    password = os.getenv("DB_PASSWORD")
    if not password:
        raise RuntimeError("請設定 DB_PASSWORD 環境變數")

    return {
        "host": os.getenv("DB_HOST", "localhost"),
        "port": int(os.getenv("DB_PORT", "5432")),
        "dbname": os.getenv("DB_NAME", "virtual_cafe_world"),
        "user": os.getenv("DB_USER", "elena"),
        "password": password,
    }


def connect_database() -> psycopg.Connection:
    load_local_env()
    return psycopg.connect(**get_database_config())
