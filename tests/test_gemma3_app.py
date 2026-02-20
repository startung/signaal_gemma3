import json
from unittest.mock import MagicMock, patch

import httpx

from gemma3_app import Gemma3App


def make_app(tmp_path):
    return Gemma3App(data_dir=tmp_path)


def test_help_returns_usage_without_calling_ollama(tmp_path):
    app = make_app(tmp_path)
    with patch.object(app._client, "chat") as mock_chat:
        result = list(app.handle("help", sender="+447123456789"))
    mock_chat.assert_not_called()
    assert len(result) > 0
    assert all(isinstance(line, str) for line in result)


def test_help_is_case_insensitive(tmp_path):
    app = make_app(tmp_path)
    with patch.object(app._client, "chat") as mock_chat:
        upper = list(app.handle("HELP", sender="+447123456789"))
        mixed = list(app.handle("Help", sender="+447123456789"))
    mock_chat.assert_not_called()
    assert upper == mixed


def test_clear_deletes_history(tmp_path):
    app = make_app(tmp_path)
    with patch.object(app._client, "chat", return_value=make_stream("Hi!\n")):
        list(app.handle("hello", sender="+447123456789"))

    history_file = tmp_path / "gemma3" / "+447123456789.json"
    assert history_file.exists()

    with patch.object(app._client, "chat"):
        list(app.handle("clear", sender="+447123456789"))

    assert not history_file.exists()


def test_clear_returns_confirmation_without_calling_ollama(tmp_path):
    app = make_app(tmp_path)
    with patch.object(app._client, "chat") as mock_chat:
        result = list(app.handle("clear", sender="+447123456789"))
    mock_chat.assert_not_called()
    assert len(result) > 0
    assert all(isinstance(line, str) for line in result)


def test_clear_is_case_insensitive(tmp_path):
    app = make_app(tmp_path)
    with patch.object(app._client, "chat") as mock_chat:
        upper = list(app.handle("CLEAR", sender="+447123456789"))
        mixed = list(app.handle("Clear", sender="+447123456789"))
    mock_chat.assert_not_called()
    assert upper == mixed


def test_clear_with_no_history(tmp_path):
    app = make_app(tmp_path)
    with patch.object(app._client, "chat") as mock_chat:
        result = list(app.handle("clear", sender="+447123456789"))
    mock_chat.assert_not_called()
    assert len(result) > 0


def make_stream(*texts):
    for text in texts:
        chunk = MagicMock()
        chunk.message.content = text
        yield chunk


def test_handle_yields_lines(tmp_path):
    app = make_app(tmp_path)
    with patch.object(app._client, "chat", return_value=make_stream("Hello from Gemma3!\n")):
        result = list(app.handle("hello", sender="+447123456789"))
    assert result == ["Hello from Gemma3!"]


def test_handle_splits_on_newlines(tmp_path):
    app = make_app(tmp_path)
    with patch.object(app._client, "chat", return_value=make_stream("Line one\nLine two\n")):
        result = list(app.handle("hello", sender="+447123456789"))
    assert result == ["Line one", "Line two"]


def test_handle_ignores_blank_lines(tmp_path):
    app = make_app(tmp_path)
    with patch.object(app._client, "chat", return_value=make_stream("Line one\n\nLine two\n")):
        result = list(app.handle("hello", sender="+447123456789"))
    assert result == ["Line one", "Line two"]


def test_history_saved_to_disk(tmp_path):
    app = make_app(tmp_path)
    with patch.object(app._client, "chat", return_value=make_stream("Hi!\n")):
        list(app.handle("hello", sender="+447123456789"))

    history_file = tmp_path / "gemma3" / "+447123456789.json"
    assert history_file.exists()
    history = json.loads(history_file.read_text())
    assert history == [
        {"role": "user", "content": "hello"},
        {"role": "assistant", "content": "Hi!\n"},
    ]


def test_history_sent_to_ollama_on_subsequent_calls(tmp_path):
    app = make_app(tmp_path)

    with patch.object(app._client, "chat", return_value=make_stream("Hi!\n")):
        list(app.handle("hello", sender="+447123456789"))

    with patch.object(app._client, "chat", return_value=make_stream("Sure!\n")) as mock_chat:
        list(app.handle("can you help?", sender="+447123456789"))

    mock_chat.assert_called_once_with(
        model="gemma3:12b-it-qat",
        messages=[
            {"role": "user", "content": "hello"},
            {"role": "assistant", "content": "Hi!\n"},
            {"role": "user", "content": "can you help?"},
        ],
        stream=True,
    )


def test_different_senders_have_separate_history(tmp_path):
    app = make_app(tmp_path)

    with patch.object(app._client, "chat", return_value=make_stream("Hello Alice!\n")):
        list(app.handle("hi", sender="+441111111111"))

    with patch.object(app._client, "chat", return_value=make_stream("Hello Bob!\n")) as mock_chat:
        list(app.handle("hi", sender="+442222222222"))

    mock_chat.assert_called_once_with(
        model="gemma3:12b-it-qat",
        messages=[{"role": "user", "content": "hi"}],
        stream=True,
    )


def test_ollama_unavailable_returns_error_message(tmp_path):
    app = make_app(tmp_path)
    with patch.object(app._client, "chat", side_effect=httpx.ConnectError("Connection refused")):
        result = list(app.handle("hello", sender="+447123456789"))
    assert len(result) > 0
    assert all(isinstance(line, str) for line in result)


def test_ollama_unavailable_does_not_save_history(tmp_path):
    app = make_app(tmp_path)
    with patch.object(app._client, "chat", side_effect=httpx.ConnectError("Connection refused")):
        list(app.handle("hello", sender="+447123456789"))

    history_file = tmp_path / "gemma3" / "+447123456789.json"
    assert not history_file.exists()
