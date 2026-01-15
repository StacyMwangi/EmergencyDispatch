from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
	db_host: str = "localhost"
	db_port: int = 3306
	db_user: str = "root"
	db_password: str = ""
	db_name: str = "emergency_dispatch"
	backend_host: str = "0.0.0.0"
	backend_port: int = 8000
	cors_origins: str = "*"  # comma-separated or "*" 

	class Config:
		env_file = ".env"
		extra = "ignore"


@lru_cache
def get_settings() -> Settings:
	return Settings()


