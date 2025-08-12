from pydantic_settings import BaseSettings, SettingsConfigDict


class Config(BaseSettings):
    model_config = SettingsConfigDict(env_file="../.env")

    # From local .env file
    API_URL: str | None = None
    CLIENT_ID: str | None = None
    CLIENT_SECRET: str | None = None


settings = Config()