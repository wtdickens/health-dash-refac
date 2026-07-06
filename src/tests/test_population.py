from src.import_data.utils import to_int


def test_to_int_accepts_integer_string() -> None:
	assert to_int("42") == 42


def test_to_int_uses_default_for_bad_values() -> None:
	assert to_int("not-a-number", default=7) == 7
