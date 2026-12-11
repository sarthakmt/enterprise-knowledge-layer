import sqlite3
from contextlib import closing

import enterprise_knowledge_layer


def test_package_is_importable():
    assert enterprise_knowledge_layer.__name__ == "enterprise_knowledge_layer"


def test_sqlite_runtime_is_available():
    with closing(sqlite3.connect(":memory:")) as connection:
        assert connection.execute("SELECT 1").fetchone() == (1,)
