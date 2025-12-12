"""
Pydantic схемы для валидации запросов и ответов API
"""
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime


class TextAnalysisRequest(BaseModel):
    """Запрос на анализ текста"""
    text: str = Field(..., description="Текст для анализа")
    competitor_name: Optional[str] = Field(None, description="Название конкурента")


class ImageAnalysisRequest(BaseModel):
    """Запрос на анализ изображения"""
    image_url: Optional[str] = Field(None, description="URL изображения")
    image_base64: Optional[str] = Field(None, description="Base64 изображения")
    competitor_name: Optional[str] = Field(None, description="Название конкурента")


class ParseRequest(BaseModel):
    """Запрос на парсинг сайта"""
    url: str = Field(..., description="URL сайта для парсинга")
    competitor_name: Optional[str] = Field(None, description="Название конкурента")


class AnalysisResult(BaseModel):
    """Результат анализа"""
    competitor_name: Optional[str] = None
    analysis_type: str  # "text" | "image" | "parse"
    timestamp: datetime
    result: Dict[str, Any]
    
    # Поля для анализа дизайна/анимации
    design_score: Optional[float] = Field(None, ge=0, le=10, description="Оценка дизайна (0-10)")
    animation_potential: Optional[float] = Field(None, ge=0, le=10, description="Потенциал анимации (0-10)")
    visual_style: Optional[str] = None
    color_palette: Optional[List[str]] = None
    typography_score: Optional[float] = None
    user_experience_score: Optional[float] = None


class HistoryResponse(BaseModel):
    """Ответ с историей запросов"""
    history: List[AnalysisResult]
    total: int


class ErrorResponse(BaseModel):
    """Ответ об ошибке"""
    error: str
    detail: Optional[str] = None

