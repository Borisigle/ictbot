from functools import lru_cache
from pathlib import Path
from typing import Optional

from pydantic_settings import BaseSettings, SettingsConfigDict


BACKEND_DIR = Path(__file__).resolve().parents[2]
ENV_CANDIDATES = [
    BACKEND_DIR / ".env",
    BACKEND_DIR.parent / ".env",
    Path.cwd() / ".env",
]

for candidate in ENV_CANDIDATES:
    if candidate.exists():
        ENV_FILE = candidate
        break
else:
    ENV_FILE = BACKEND_DIR.parent / ".env"


class Settings(BaseSettings):
    binance_api_key: Optional[str] = None
    binance_api_secret: Optional[str] = None
    binance_base_url: str = "https://api.binance.com"

    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        env_file_encoding="utf-8",
        case_sensitive=False,
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
