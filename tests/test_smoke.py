import pytest

from app.llm import build_messages


def test_build_messages_wraps_prompt():
    assert build_messages("hi") == [{"role": "user", "content": "hi"}]


def test_build_messages_rejects_empty():
    with pytest.raises(ValueError):
        build_messages("   ")
