import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import database


class TestDatabase(unittest.TestCase):
    """驗證本機環境載入、環境選擇及 PostgreSQL 連線設定。"""
    def test_load_local_env_sets_missing_variables(self):
        with tempfile.TemporaryDirectory() as directory:
            env_file = Path(directory) / ".env.local"
            env_file.write_text(
                'DB_PASSWORD="secret"\nDB_HOST=db.example\n# ignored\n',
                encoding="utf-8",
            )
            with (
                patch.object(database, "__file__", str(Path(directory) / "database.py")),
                patch.dict(os.environ, {}, clear=True),
            ):
                database.load_local_env()

                self.assertEqual(os.getenv("DB_PASSWORD"), "secret")
                self.assertEqual(os.getenv("DB_HOST"), "db.example")

    def test_load_local_env_does_not_overwrite_existing_variables(self):
        with tempfile.TemporaryDirectory() as directory:
            env_file = Path(directory) / ".env.local"
            env_file.write_text("DB_PASSWORD=from-file\n", encoding="utf-8")

            with (
                patch.object(database, "__file__", str(Path(directory) / "database.py")),
                patch.dict(os.environ, {"DB_PASSWORD": "existing"}, clear=True),
            ):
                database.load_local_env()
                self.assertEqual(os.environ["DB_PASSWORD"], "existing")

    def test_load_local_env_ignores_missing_file(self):
        with (
            patch.object(database.Path, "is_file", return_value=False),
            patch.dict(os.environ, {}, clear=True),
        ):
            database.load_local_env()
            self.assertEqual(dict(os.environ), {})

    def test_get_database_config_requires_password(self):
        # 設定有效環境後，再驗證缺少密碼會產生對應錯誤。
        with patch.dict(
            os.environ,
            {"DB_ENV": "development"},
            clear=True,
        ):
            with self.assertRaisesRegex(
                RuntimeError,
                "請設定 DB_PASSWORD",
            ):
                database.get_database_config()

    def test_get_database_config_uses_environment_values(self):
        env = {
            "DB_ENV": "testing",
            "DB_PASSWORD": "secret",
            "DB_HOST": "db.example",
            "DB_PORT": "6543",
            "DB_NAME": "cafe_test",
            "DB_USER": "tester",
        }

        with patch.dict(os.environ, env, clear=True):
            self.assertEqual(
                database.get_database_config(),
                {
                    "host": "db.example",
                    "port": 6543,
                    "dbname": "virtual_cafe_world_test",
                    "user": "tester",
                    "password": "secret",
                },
            )

    def test_get_database_config_uses_defaults(self):
        # 未指定連線參數時，應使用預設主機、連接埠與開發資料庫名稱。
        with patch.dict(
            os.environ,
            {
                "DB_ENV": "development",
                "DB_PASSWORD": "secret",
            },
            clear=True,
        ):
            config = database.get_database_config()

            self.assertEqual(config["host"], "localhost")
            self.assertEqual(config["port"], 5432)
            self.assertEqual(config["dbname"], "virtual_cafe_world")
            self.assertEqual(config["user"], "elena")

    def test_connect_database_loads_env_and_connects_with_config(self):
        config = {
            "host": "db.example",
            "port": 5432,
            "dbname": "cafe_test",
            "user": "tester",
            "password": "secret",
        }
        connection = object()

        with (
            patch.object(database, "load_local_env") as load_env,
            patch.object(database, "get_database_config", return_value=config),
            patch.object(database.psycopg, "connect", return_value=connection) as connect,
        ):
            result = database.connect_database()

        load_env.assert_called_once_with()
        connect.assert_called_once_with(**config)
        self.assertIs(result, connection)


if __name__ == "__main__":
    unittest.main()
