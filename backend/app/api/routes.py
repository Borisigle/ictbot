from fastapi import APIRouter

from app.core.config import get_settings

router = APIRouter()


@router.get("/health", summary="Application health check")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/binance-config", summary="Inspect configured Binance settings")
def binance_config() -> dict[str, str | None]:
    settings = get_settings()
    return {
        "binanceBaseUrl": settings.binance_base_url,
        "hasCredentials": bool(settings.binance_api_key and settings.binance_api_secret),
    }
