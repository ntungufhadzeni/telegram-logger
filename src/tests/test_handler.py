import pytest
from unittest.mock import Mock, patch
from telegram_logger.handler import TelegramSink, setup_telegram_logger


@pytest.fixture
def mock_requests_post():
    with patch("telegram_logger.handler.requests.post") as mock_post:
        yield mock_post


def test_sink_initialization():
    sink = TelegramSink("bot_token", "chat_id")
    assert sink.bot_token == "bot_token"
    assert sink.chat_id == "chat_id"
    assert sink.levels == ["ERROR", "CRITICAL"]
    assert sink.project_name is None


def test_sink_call_sends_message_with_project_name(mock_requests_post):
    sink = TelegramSink("token", "123", levels=["ERROR"], project_name="MyService")

    # Mock the loguru message object structure
    mock_message = Mock()
    mock_record = {
        "level": Mock(),
        "message": "Something went wrong"
    }
    mock_record["level"].name = "ERROR"
    mock_message.record = mock_record

    # Call the sink
    sink(mock_message)

    expected_url = "https://api.telegram.org/bottoken/sendMessage"
    expected_data = {
        "chat_id": "123",
        "text": "[MyService] [ERROR] Something went wrong"
    }
    mock_requests_post.assert_called_once_with(expected_url, data=expected_data)


def test_sink_call_sends_message_without_project_name(mock_requests_post):
    sink = TelegramSink("token", "123", levels=["INFO"])

    mock_message = Mock()
    mock_record = {
        "level": Mock(),
        "message": "Just info"
    }
    mock_record["level"].name = "INFO"
    mock_message.record = mock_record

    sink(mock_message)

    expected_data = {
        "chat_id": "123",
        "text": "[INFO] Just info"
    }
    mock_requests_post.assert_called_once()
    assert mock_requests_post.call_args[1]['data'] == expected_data


def test_sink_filters_excluded_levels(mock_requests_post):
    sink = TelegramSink("token", "123", levels=["ERROR"])

    mock_message = Mock()
    mock_record = {
        "level": Mock(),
        "message": "Debug message"
    }
    mock_record["level"].name = "DEBUG"
    mock_message.record = mock_record

    sink(mock_message)

    mock_requests_post.assert_not_called()


def test_setup_telegram_logger():
    # Patch logger.add to verify it's called
    with patch("telegram_logger.handler.logger.add") as mock_add:
        result_logger = setup_telegram_logger("token", "123", project_name="Proj")

        mock_add.assert_called_once()
        # Verify the sink passed to logger.add is correct
        args, _ = mock_add.call_args
        sink_arg = args[0]
        assert isinstance(sink_arg, TelegramSink)
        assert sink_arg.project_name == "Proj"
        assert result_logger is not None
