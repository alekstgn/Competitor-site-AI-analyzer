"""
Конфигурация приложения с поддержкой Pydantic Settings и ProxyAPI
"""
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Настройки приложения"""
    
    # OpenAI API
    OPENAI_API_KEY: Optional[str] = None
    OPENAI_BASE_URL: Optional[str] = None  # Для ProxyAPI
    
    # Модель для анализа
    OPENAI_MODEL: str = "gpt-4o-mini"
    
    # Настройки парсинга
    SELENIUM_HEADLESS: bool = True
    SELENIUM_TIMEOUT: int = 30
    
    # URL конкурентов для парсинга (можно добавить в .env)
    COMPETITOR_URLS: list[str] = [
        "https://example.com/competitor1",
        "https://example.com/competitor2",
        "https://example.com/competitor3",
    ]
    
    # История запросов
    HISTORY_LIMIT: int = 20
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True


# Глобальный экземпляр настроек
settings = Settings()

