import os
from pathlib import Path

import psycopg

# 開發與測試環境使用不同資料庫，避免測試資料影響正式開發資料。
DATABASE_NAMES = {
    "development": "virtual_cafe_world",
    "testing": "virtual_cafe_world_test",
}


def load_local_env() -> None:
    """載入 backend/.env.local，且不覆寫已存在於系統環境的變數。"""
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


def get_database_config(
    environment: str | None = None
) -> dict[str, str | int]:
    """依環境名稱組合 PostgreSQL 連線設定並驗證必要參數。"""
    if environment is None:
        environment = os.getenv("DB_ENV")

    # 只有允許的環境名稱才能對應到受管理的資料庫名稱。
    if environment is None or environment not in DATABASE_NAMES:
        raise RuntimeError(
            "請設定有效的 DB_ENV：development 或 testing"
        )

    password = os.getenv("DB_PASSWORD")

    if not password:
        raise RuntimeError("請設定 DB_PASSWORD 環境變數")

    return {
        "host": os.getenv("DB_HOST", "localhost"),
        "port": int(os.getenv("DB_PORT", "5432")),
        "dbname": DATABASE_NAMES[environment],
        "user": os.getenv("DB_USER", "elena"),
        "password": password,
    }


def connect_database(
    environment: str | None = None
) -> psycopg.Connection:
    """載入本機環境變數後建立 PostgreSQL 連線。"""
    load_local_env()

    return psycopg.connect(
        **get_database_config(environment)
    )