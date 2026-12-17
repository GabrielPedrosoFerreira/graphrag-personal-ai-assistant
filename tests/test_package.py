import personal_assistant


def test_package_exposes_version() -> None:
    assert personal_assistant.__version__ == "0.1.0"
