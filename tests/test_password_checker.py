import pytest

from src.password_checker import generate_password, missing_requirements


def test_accepts_password_meeting_all_requirements():
    assert missing_requirements("Abcdef1!") == []


def test_reports_missing_requirements():
    missing = missing_requirements("abcdef")
    assert len(missing) == 4
    assert any("uppercase" in item.lower() for item in missing)
    assert any("digit" in item.lower() for item in missing)
    assert any("special" in item.lower() for item in missing)
    assert any("8 characters" in item for item in missing)


@pytest.mark.parametrize("length", [8, 12, 20])
def test_generated_passwords_meet_all_requirements(length):
    password = generate_password(length)
    assert len(password) == length
    assert missing_requirements(password) == []


def test_rejects_too_short_generated_password():
    with pytest.raises(ValueError):
        generate_password(7)
