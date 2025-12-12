# 🏗️ Архитектура системы

Подробное описание архитектуры AI-анализатора конкурентов

## 📐 Общая архитектура

```
┌─────────────────┐
│   Frontend      │  HTML/CSS/JS
│   (Browser)     │
└────────┬────────┘
         │ HTTP/REST API
         ▼
┌─────────────────┐
│   FastAPI       │  backend/main.py
│   Application   │
└────────┬────────┘
         │
    ┌────┴────┬──────────┬──────────┐
    ▼         ▼          ▼          ▼
┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐
│ OpenAI │ │Parser  │ │History │ │Logger  │
│Service │ │Service │ │Service │ │Service │
└────────┘ └────────┘ └────────┘ └────────┘
    │         │          │
    ▼         ▼          ▼
┌─────────────────────────────────┐
│   External Services              │
│   - OpenAI API                   │
│   - Selenium/ChromeDriver        │
│   - File System (data/)          │
└─────────────────────────────────┘
```

## 🔧 Компоненты системы

### 1. Frontend (frontend/)

**index.html** - Главная страница с 4 вкладками:
- Анализ текста
- Анализ изображения
- Парсинг сайта
- История

**static/style.css** - Стили с темной темой и градиентами

**static/script.js** - JavaScript для:
- Управления вкладками
- Отправки запросов к API
- Отображения результатов
- Работы с историей

### 2. Backend (backend/)

#### config.py
Конфигурация через Pydantic Settings:
- `OPENAI_API_KEY` - ключ API
- `OPENAI_BASE_URL` - URL для ProxyAPI
- `SELENIUM_HEADLESS` - режим браузера
- `HISTORY_LIMIT` - лимит истории

#### schemas.py
Pydantic модели для валидации:
- `TextAnalysisRequest` - запрос анализа текста
- `ImageAnalysisRequest` - запрос анализа изображения
- `ParseRequest` - запрос парсинга
- `AnalysisResult` - результат анализа
- `HistoryResponse` - ответ с историей

#### services.py

**OpenAIService** - работа с OpenAI API:
- `analyze_text()` - анализ текста через GPT-4o-mini
- `analyze_image()` - анализ изображений через Vision API

**ParsingService** - парсинг веб-сайтов:
- `parse_website()` - сбор данных через Selenium
- Автоматический скриншот страницы
- Интеграция с OpenAI для анализа

**HistoryService** - управление историей:
- `add_to_history()` - сохранение результата
- `get_history()` - получение истории
- `clear_history()` - очистка истории
- Хранение в JSON файле

#### main.py
FastAPI приложение с эндпоинтами:
- `POST /analyze_text` - анализ текста
- `POST /analyze_image` - анализ изображения
- `POST /parse_demo` - парсинг сайта
- `GET /history` - получение истории
- `DELETE /history` - очистка истории

## 🔄 Потоки данных

### Анализ текста

```
User Input → Frontend → POST /analyze_text
                         ↓
                    OpenAIService.analyze_text()
                         ↓
                    OpenAI API (GPT-4o-mini)
                         ↓
                    JSON Response
                         ↓
                    HistoryService.add_to_history()
                         ↓
                    Response to Frontend
```

### Анализ изображения

```
User Upload → Frontend → POST /analyze_image (multipart/form-data)
                          ↓
                     OpenAIService.analyze_image()
                          ↓
                     OpenAI Vision API
                          ↓
                     JSON Response
                          ↓
                     HistoryService.add_to_history()
                          ↓
                     Response to Frontend
```

### Парсинг сайта

```
User URL → Frontend → POST /parse_demo
                      ↓
                 ParsingService.parse_website()
                      ↓
                 Selenium → ChromeDriver
                      ↓
                 Extract: title, text, screenshot
                      ↓
                 OpenAIService.analyze_text()
                      ↓
                 Combined Result
                      ↓
                 HistoryService.add_to_history()
                      ↓
                 Response to Frontend
```

## 💾 Хранение данных

### История запросов
- Формат: JSON
- Файл: `data/history.json`
- Структура: массив объектов `AnalysisResult`
- Лимит: настраивается через `HISTORY_LIMIT`

### Скриншоты
- Формат: PNG
- Папка: `data/`
- Имя: `screenshot_{competitor_name}.png`

## 🔐 Безопасность

1. **API ключи** - хранятся в `.env`, не коммитятся в Git
2. **Валидация** - все входные данные валидируются через Pydantic
3. **CORS** - настроен для работы с фронтендом
4. **Ошибки** - обрабатываются и логируются

## 🚀 Производительность

- **Асинхронность** - FastAPI использует async/await
- **Кэширование** - история хранится локально
- **Таймауты** - настройка таймаутов для Selenium
- **Headless режим** - для быстрого парсинга

## 🔌 Интеграции

### OpenAI API
- Модель: GPT-4o-mini (настраивается)
- Endpoints: Chat Completions, Vision API
- Поддержка ProxyAPI для России

### Selenium
- Браузер: Chrome
- Драйвер: ChromeDriver (автоматическая установка)
- Режим: Headless (настраивается)

## 📦 Развертывание

### Development
```bash
python run.py
```

### Production
```bash
uvicorn backend.main:app --host 0.0.0.0 --port 8000
```

### Desktop App
```bash
python build.py
```

## 🔄 Расширение функционала

### Добавление нового типа анализа

1. Создайте новый метод в `OpenAIService`
2. Добавьте схему в `schemas.py`
3. Создайте эндпоинт в `main.py`
4. Добавьте UI в `frontend/index.html`

### Изменение промптов

Промпты находятся в методах:
- `OpenAIService.analyze_text()` - для текста
- `OpenAIService.analyze_image()` - для изображений

Измените промпты под вашу нишу!

---

**Подробнее:** [README.md](README.md) | [docs.md](docs.md)

