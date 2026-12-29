"""Application settings, read from environment variables (and a local .env file).

Keeping all configuration in one typed object means a missing or malformed
setting fails loudly at startup instead of somewhere deep in a request.
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "RobOracle"
    database_url: str = "postgresql+psycopg://roboracle:roboracle@localhost:5432/roboracle"


settings = Settings()
