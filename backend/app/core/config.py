from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Vault Agent API"
    database_url: str = "postgresql+psycopg://postgres:postgres@localhost:5432/vault_agent"
    upload_dir: str = "./uploads"

    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=False,
        extra="ignore",
    )


settings = Settings()