from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Kafka settings
    KAFKA_HOST: str = "kafka"
    KAFKA_PORT: str = "9092"

    # ClickHouse db settings
    CH_HOST: str = "clickhouse-clickhouse-1"
    CH_PORT: int = 8123
    CH_USER: str = "avdeev"
    CH_PASS: str = "avdeev97"

    model_config = SettingsConfigDict(
        case_sensitive=False,
    )

    @property
    def kafka_connection(self) -> str:
        return f"{self.KAFKA_HOST}:{self.KAFKA_PORT}"


settings = None


@lru_cache(maxsize=1)
def set_settings() -> Settings:
    global settings
    if not isinstance(settings, Settings):
        settings = Settings()  # pyright: ignore[reportCallIssue]
    return settings


settings = set_settings()
