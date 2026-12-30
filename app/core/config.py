from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    cinema_name: str
    admin_key: str
    environment: str
    database_url: str
    resend_api_key: str

# singleton
settings = Settings()
