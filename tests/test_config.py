from app.core.config import Settings


def test_database_url_built_from_env_vars(monkeypatch):

    monkeypatch.setenv("POSTGRES_USER", "test_user")
    monkeypatch.setenv("POSTGRES_PASSWORD", "test_password")
    monkeypatch.setenv("POSTGRES_DB", "test_db")
    monkeypatch.setenv("POSTGRES_HOST", "test_host")
    monkeypatch.setenv("POSTGRES_PORT", "5555")
    settings = Settings(_env_file=None)

    assert settings.database_url.username == "test_user"
    assert settings.database_url.password == "test_password"
    assert settings.database_url.database == "test_db"
    assert settings.database_url.host == "test_host"
    assert settings.database_url.port == 5555


def test_password_not_exposed(monkeypatch):
    monkeypatch.setenv("POSTGRES_PASSWORD", "test_password")
    settings = Settings(_env_file=None)

    assert settings.postgres_password.get_secret_value() == "test_password"
    assert "test_password" not in repr(settings)
    assert "test_password" not in str(settings.database_url)
