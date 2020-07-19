from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(hide_input_in_errors=True)

    # Logs
    log_level: str = "INFO"

    # DB
    db_user: str
    db_password: str
    db_name: str
    db_host: str
    db_pool_size: int = 5
    db_max_overflow: int = 10
    db_pool_timeout: int = 30


settings = Settings()
