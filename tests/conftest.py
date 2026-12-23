import pytest
from daily_jokes import db, agent

@pytest.fixture(autouse=True)
def temp_db(tmp_path, monkeypatch):
    """Sets temporary db path for all tests"""
    monkeypatch.setattr(db, "DB_PATH", tmp_path / "test.db")
    db.init_db()
