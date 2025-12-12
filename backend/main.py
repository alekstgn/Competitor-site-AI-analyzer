"""
FastAPI приложение - основной файл с эндпоинтами
"""
from fastapi import FastAPI, HTTPException, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, FileResponse
from datetime import datetime
import base64
from pathlib import Path
from typing import Optional

from backend.schemas import (
    TextAnalysisRequest,
    ImageAnalysisRequest,
    ParseRequest,
    AnalysisResult,
    HistoryResponse,
    ErrorResponse
)
from backend.services import OpenAIService, ParsingService, HistoryService

# Инициализация FastAPI
app = FastAPI(
    title="AI-анализатор конкурентов",
    description="Персональный AI-анализатор рынка конкурентов",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Инициализация сервисов
openai_service = OpenAIService()
parsing_service = ParsingService()
history_service = HistoryService()

# Монтирование статических файлов
frontend_path = Path("frontend")
if frontend_path.exists():
    app.mount("/static", StaticFiles(directory="frontend"), name="static")


@app.get("/", response_class=HTMLResponse)
async def root():
    """Главная страница - возвращает frontend"""
    index_path = Path("frontend") / "index.html"
    if index_path.exists():
        return FileResponse(index_path)
    return HTMLResponse("<h1>AI-анализатор конкурентов</h1><p>Frontend не найден</p>")


@app.post("/analyze_text", response_model=AnalysisResult)
async def analyze_text(request: TextAnalysisRequest):
    """
    Анализ текста конкурента
    
    Args:
        request: Запрос с текстом для анализа
        
    Returns:
        Результат анализа
    """
    try:
        result_data = await openai_service.analyze_text(
            text=request.text,
            competitor_name=request.competitor_name
        )
        
        # Создаем AnalysisResult
        analysis_result = AnalysisResult(
            competitor_name=result_data.get("competitor_name"),
            analysis_type="text",
            timestamp=datetime.now(),
            result=result_data,
            design_score=result_data.get("design_score"),
            animation_potential=result_data.get("animation_potential")
        )
        
        # Сохраняем в историю
        history_service.add_to_history(analysis_result)
        
        return analysis_result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/analyze_image", response_model=AnalysisResult)
async def analyze_image(
    image_url: Optional[str] = Form(None),
    competitor_name: Optional[str] = Form(None),
    file: Optional[UploadFile] = File(None)
):
    """
    Анализ изображения (дизайна/лендинга)
    
    Args:
        image_url: URL изображения
        competitor_name: Название конкурента
        file: Загруженный файл изображения
        
    Returns:
        Результат анализа
    """
    try:
        image_base64 = None
        
        # Если загружен файл, конвертируем в base64
        if file:
            contents = await file.read()
            image_base64 = base64.b64encode(contents).decode('utf-8')
        
        result_data = await openai_service.analyze_image(
            image_url=image_url,
            image_base64=image_base64,
            competitor_name=competitor_name
        )
        
        # Создаем AnalysisResult
        analysis_result = AnalysisResult(
            competitor_name=result_data.get("competitor_name"),
            analysis_type="image",
            timestamp=datetime.now(),
            result=result_data,
            design_score=result_data.get("design_score"),
            animation_potential=result_data.get("animation_potential"),
            visual_style=result_data.get("visual_style"),
            color_palette=result_data.get("color_palette"),
            user_experience_score=result_data.get("user_experience_score")
        )
        
        # Сохраняем в историю
        history_service.add_to_history(analysis_result)
        
        return analysis_result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/parse_demo", response_model=AnalysisResult)
async def parse_demo(request: ParseRequest):
    """
    Парсинг и анализ сайта конкурента через Selenium
    
    Args:
        request: Запрос с URL для парсинга
        
    Returns:
        Результат парсинга и анализа
    """
    try:
        result_data = await parsing_service.parse_website(
            url=request.url,
            competitor_name=request.competitor_name
        )
        
        # Извлекаем анализ из результата
        analysis = result_data.get("analysis", {})
        
        # Создаем AnalysisResult
        analysis_result = AnalysisResult(
            competitor_name=result_data.get("competitor_name"),
            analysis_type="parse",
            timestamp=datetime.now(),
            result=result_data,
            design_score=analysis.get("design_score"),
            animation_potential=analysis.get("animation_potential")
        )
        
        # Сохраняем в историю
        history_service.add_to_history(analysis_result)
        
        return analysis_result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/history", response_model=HistoryResponse)
async def get_history():
    """
    Получение истории последних запросов
    
    Returns:
        История запросов
    """
    try:
        history = history_service.get_history()
        return HistoryResponse(history=history, total=len(history))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.delete("/history")
async def clear_history():
    """
    Очистка истории запросов
    
    Returns:
        Подтверждение очистки
    """
    try:
        history_service.clear_history()
        return {"message": "История очищена"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/health")
async def health():
    """Проверка здоровья приложения"""
    return {"status": "ok", "service": "AI-анализатор конкурентов"}

