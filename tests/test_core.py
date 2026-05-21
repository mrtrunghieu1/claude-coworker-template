import pytest

from claude_coworker_template import normalise_text


def test_normalise_text_collapses_whitespace() -> None:
    assert normalise_text("  hello   world  ") == "hello world"


def test_normalise_text_handles_newlines() -> None:
    assert normalise_text("hello\n\nworld") == "hello world"


def test_normalise_text_rejects_non_string() -> None:
    with pytest.raises(TypeError, match="text must be a string"):
        normalise_text(123)  # type: ignore[arg-type]
