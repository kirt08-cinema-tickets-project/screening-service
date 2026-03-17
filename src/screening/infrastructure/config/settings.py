import os
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

from src.screening.infrastructure.config.grpcConfig import GrpcConfig
from src.screening.infrastructure.config.mongoConfig import MongoConfig
from src.screening.infrastructure.config.loggerConfig import LoggerConfig


BASE_DIR = Path(__file__).resolve().parent.parent.parent.parent 
env_name = os.getenv("ENVIRONMENT", "development").lower()
env_file = BASE_DIR / f".env.{env_name}.local"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        case_sensitive=False,
        env_file = env_file,
        env_prefix="SCREENING_SERVICE__",
        env_nested_delimiter="__"
    )
    logger: LoggerConfig = LoggerConfig()
    mongo: MongoConfig = MongoConfig()
    grpc: GrpcConfig = GrpcConfig()

settings = Settings()