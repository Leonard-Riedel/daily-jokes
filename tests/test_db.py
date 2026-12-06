import pytest
from daily_jokes import db

@pytest.fixture(autouse=True)
def temp_db(tmp_path, monkeypatch):
    monkeypatch.setattr(db, "DB_PATH", tmp_path / "test.db")
    db.init_db()

def test_insert_joke():
    joke_id = db.insert_joke("funny joke")
    assert isinstance(joke_id, int)

def test_count_jokes():
    assert db.count_jokes(status=db.Status.REVIEW) == 0
    db.insert_joke("funny joke")
    assert db.count_jokes(status=db.Status.REVIEW) == 1

def test_read_jokes():
    new_joke = "funny_joke"
    new_joke_id = db.insert_joke(new_joke)
    assert db.read_jokes(status=db.Status.REVIEW) == [{"id": new_joke_id, "text": new_joke}]

  

