import pytest

from slugger.core import slugify


@pytest.mark.parametrize(
    ("kwargs", "expected"),
    [
        ({"text": ""}, ""),
        ({"text": "Hello World"}, "hello-world"),
        ({"text": "  Hello   World  "}, "hello-world"),
        ({"text": "Hello, World!"}, "hello-world"),
        ({"text": "---abc---"}, "abc"),
        ({"text": "C++ 与 Python"}, "c-与-python"),
        ({"text": "ÀÉÎ"}, "àéî"),
        ({"text": "abcde fghij", "max_length": 6}, "abcde"),
        ({"text": "Hello World", "separator": "_"}, "hello_world"),
        ({"text": "Hello", "separator": "_"}, "hello"),
    ],
)
def test_slugify(kwargs: dict[str, object], expected: str) -> None:
    assert slugify(**kwargs) == expected


def test_slugify_idempotence() -> None:
    assert slugify(slugify(" Hello, World! ")) == slugify(" Hello, World! ")


def test_slugify_raises_type_error() -> None:
    with pytest.raises(TypeError):
        assert slugify("Hello", "_")
