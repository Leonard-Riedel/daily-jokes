from unittest.mock import MagicMock
import pytest
from daily_jokes import agent

@pytest.mark.parametrize("count,result_value,expected", [(1, True, "Generated 1 of 1 jokes."), (1, False, "Generated 0 of 1 jokes."), (2, True, "Generated 2 of 2 jokes."), (1, Exception("Error while generating joke"), "Generated 0 of 1 jokes.")])
def test_generate_jokes(monkeypatch, count, result_value, expected):
    """Tests the result of generate_jokes"""
    
    def mock_generate_joke_result():
        if isinstance(result_value, Exception):
            raise result_value
        return result_value

    monkeypatch.setattr(agent, "generate_joke", mock_generate_joke_result)

    assert agent.generate_jokes(count=count) == expected
