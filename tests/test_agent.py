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

@pytest.mark.parametrize("stop_reason,write_joke,expected", [("end_turn", True, True), ("end_turn", False, False), ("another_reason", True, False), ("another_reason", False, False)])
def test_generate_joke(monkeypatch, stop_reason, write_joke, expected):
    mock_anthropic_client = MagicMock()
    mock_tool_runner = mock_anthropic_client.beta.messages.tool_runner.return_value

    def mock_until_done():
        if write_joke == True:
            agent.write_joke(joke="A very funny joke")
        return MagicMock(stop_reason=stop_reason)

    mock_tool_runner.until_done.side_effect = mock_until_done    
   
    monkeypatch.setattr(agent, "get_anthropic_client", lambda: mock_anthropic_client)

    assert agent.generate_joke() == expected
