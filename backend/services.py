"""
Сервисы для работы с OpenAI, парсингом, историей и логированием
"""
import json
import base64
import logging
import requests
from typing import Optional, Dict, Any, List
from datetime import datetime
from pathlib import Path

from openai import OpenAI
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

from backend.config import settings
from backend.schemas import AnalysisResult

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class OpenAIService:
    """Сервис для работы с OpenAI API"""
    
    def __init__(self):
        """Инициализация клиента OpenAI"""
        api_key = settings.OPENAI_API_KEY
        base_url = settings.OPENAI_BASE_URL or "https://api.openai.com/v1"
        
        if not api_key:
            logger.warning("OPENAI_API_KEY не установлен!")
        
        self.client = OpenAI(
            api_key=api_key,
            base_url=base_url
        )
        self.model = settings.OPENAI_MODEL
    
    async def analyze_text(self, text: str, competitor_name: Optional[str] = None) -> Dict[str, Any]:
        """
        Анализ текста конкурента
        
        Args:
            text: Текст для анализа
            competitor_name: Название конкурента
            
        Returns:
            Словарь с результатами анализа
        """
        prompt = f"""Проанализируй следующий текст конкурента и верни JSON с анализом:

Текст:
{text}

Верни JSON со следующими полями:
{{
    "summary": "краткое резюме текста",
    "key_points": ["ключевой пункт 1", "ключевой пункт 2", ...],
    "tone": "тон текста (формальный/неформальный/дружелюбный и т.д.)",
    "target_audience": "целевая аудитория",
    "strengths": ["сильная сторона 1", "сильная сторона 2", ...],
    "weaknesses": ["слабая сторона 1", "слабая сторона 2", ...],
    "design_score": число от 0 до 10 (оценка визуального стиля на основе описаний),
    "animation_potential": число от 0 до 10 (потенциал для анимации),
    "recommendations": ["рекомендация 1", "рекомендация 2", ...]
}}

Важно: верни ТОЛЬКО валидный JSON, без дополнительного текста."""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "Ты эксперт по анализу конкурентов. Всегда отвечай только валидным JSON."},
                    {"role": "user", "content": prompt}
                ],
                response_format={"type": "json_object"},
                temperature=0.7
            )
            
            result_text = response.choices[0].message.content
            result = json.loads(result_text)
            
            # Добавляем метаданные
            result["competitor_name"] = competitor_name
            result["analysis_type"] = "text"
            
            return result
            
        except Exception as e:
            logger.error(f"Ошибка при анализе текста: {e}")
            raise
    
    async def analyze_image(self, image_url: Optional[str] = None, 
                          image_base64: Optional[str] = None,
                          competitor_name: Optional[str] = None) -> Dict[str, Any]:
        """
        Анализ изображения (дизайна/лендинга)
        
        Args:
            image_url: URL изображения
            image_base64: Base64 изображения
            competitor_name: Название конкурента
            
        Returns:
            Словарь с результатами анализа
        """
        if not image_url and not image_base64:
            raise ValueError("Необходимо указать image_url или image_base64")
        
        # Подготовка изображения
        image_url_for_api = None
        if image_url:
            # Если это URL, используем его напрямую
            image_url_for_api = image_url
        elif image_base64:
            # Если base64, создаем data URL
            image_url_for_api = f"data:image/jpeg;base64,{image_base64}"
        
        prompt = """Проанализируй это изображение (лендинг/дизайн конкурента) и верни JSON с детальным анализом:

Верни JSON со следующими полями:
{
    "visual_style": "описание визуального стиля",
    "color_palette": ["цвет1", "цвет2", "цвет3", ...],
    "typography": "описание типографики",
    "layout": "описание компоновки",
    "design_score": число от 0 до 10 (общая оценка дизайна),
    "animation_potential": число от 0 до 10 (потенциал для анимации),
    "user_experience_score": число от 0 до 10 (оценка UX),
    "strengths": ["сильная сторона 1", "сильная сторона 2", ...],
    "weaknesses": ["слабая сторона 1", "слабая сторона 2", ...],
    "recommendations": ["рекомендация 1", "рекомендация 2", ...]
}

Важно: верни ТОЛЬКО валидный JSON, без дополнительного текста."""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": prompt},
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": image_url_for_api
                                }
                            }
                        ]
                    }
                ],
                response_format={"type": "json_object"},
                temperature=0.7
            )
            
            result_text = response.choices[0].message.content
            result = json.loads(result_text)
            
            # Добавляем метаданные
            result["competitor_name"] = competitor_name
            result["analysis_type"] = "image"
            
            return result
            
        except Exception as e:
            logger.error(f"Ошибка при анализе изображения: {e}")
            raise


class ParsingService:
    """Сервис для парсинга веб-сайтов через Selenium"""
    
    def __init__(self):
        """Инициализация Selenium драйвера"""
        self.timeout = settings.SELENIUM_TIMEOUT
        self.headless = settings.SELENIUM_HEADLESS
    
    def _get_driver(self) -> webdriver.Chrome:
        """Создание и настройка Chrome драйвера"""
        chrome_options = Options()
        if self.headless:
            chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--window-size=1920,1080")
        
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        return driver
    
    async def parse_website(self, url: str, competitor_name: Optional[str] = None) -> Dict[str, Any]:
        """
        Парсинг веб-сайта конкурента
        
        Args:
            url: URL сайта
            competitor_name: Название конкурента
            
        Returns:
            Словарь с результатами парсинга и анализа
        """
        driver = None
        try:
            logger.info(f"Начинаю парсинг {url}")
            driver = self._get_driver()
            driver.get(url)
            
            # Ждем загрузки страницы
            WebDriverWait(driver, self.timeout).until(
                EC.presence_of_element_located((By.TAG_NAME, "body"))
            )
            
            # Собираем данные
            title = driver.title
            meta_description = ""
            try:
                meta_desc_elem = driver.find_element(By.XPATH, "//meta[@name='description']")
                meta_description = meta_desc_elem.get_attribute("content") or ""
            except:
                pass
            
            # Получаем текст страницы
            body_text = driver.find_element(By.TAG_NAME, "body").text[:2000]  # Первые 2000 символов
            
            # Делаем скриншот
            screenshot_path = Path("data") / f"screenshot_{competitor_name or 'unknown'}.png"
            screenshot_path.parent.mkdir(exist_ok=True)
            driver.save_screenshot(str(screenshot_path))
            
            # Анализируем через OpenAI
            openai_service = OpenAIService()
            analysis = await openai_service.analyze_text(body_text, competitor_name)
            
            result = {
                "url": url,
                "title": title,
                "meta_description": meta_description,
                "screenshot_path": str(screenshot_path),
                "analysis": analysis,
                "competitor_name": competitor_name,
                "analysis_type": "parse"
            }
            
            return result
            
        except Exception as e:
            logger.error(f"Ошибка при парсинге {url}: {e}")
            raise
        finally:
            if driver:
                driver.quit()


class HistoryService:
    """Сервис для управления историей запросов"""
    
    def __init__(self):
        """Инициализация сервиса истории"""
        self.history_file = Path("data") / "history.json"
        self.history_file.parent.mkdir(exist_ok=True)
        self.limit = settings.HISTORY_LIMIT
    
    def _load_history(self) -> List[Dict[str, Any]]:
        """Загрузка истории из файла"""
        if not self.history_file.exists():
            return []
        
        try:
            with open(self.history_file, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            logger.error(f"Ошибка при загрузке истории: {e}")
            return []
    
    def _save_history(self, history: List[Dict[str, Any]]):
        """Сохранение истории в файл"""
        try:
            with open(self.history_file, "w", encoding="utf-8") as f:
                json.dump(history, f, ensure_ascii=False, indent=2, default=str)
        except Exception as e:
            logger.error(f"Ошибка при сохранении истории: {e}")
    
    def add_to_history(self, result: AnalysisResult):
        """Добавление результата в историю"""
        history = self._load_history()
        
        # Конвертируем в словарь
        result_dict = result.model_dump()
        result_dict["timestamp"] = result.timestamp.isoformat()
        
        # Добавляем в начало
        history.insert(0, result_dict)
        
        # Ограничиваем размер
        history = history[:self.limit]
        
        self._save_history(history)
    
    def get_history(self) -> List[AnalysisResult]:
        """Получение истории запросов"""
        history = self._load_history()
        
        results = []
        for item in history:
            # Конвертируем timestamp обратно в datetime
            if isinstance(item.get("timestamp"), str):
                item["timestamp"] = datetime.fromisoformat(item["timestamp"])
            results.append(AnalysisResult(**item))
        
        return results
    
    def clear_history(self):
        """Очистка истории"""
        self._save_history([])

