# 🤖 AI-анализатор конкурентов

Персональный AI-анализатор рынка конкурентов с использованием OpenAI GPT-4o-mini для анализа текстов, изображений и автоматического парсинга веб-сайтов.

## 📋 Описание

Это полнофункциональное веб-приложение для анализа конкурентов в вашей нише. Система использует искусственный интеллект для:

- 📝 **Анализа текста** - оценка контента конкурентов, выявление сильных и слабых сторон
- 🖼️ **Анализа изображений** - оценка дизайна, цветовой палитры, потенциала анимации
- 🌐 **Парсинга сайтов** - автоматический сбор данных с сайтов конкурентов через Selenium
- 📊 **Истории запросов** - сохранение и просмотр всех анализов

## ✨ Особенности

- ✅ Модульная архитектура с разделением на сервисы
- ✅ Асинхронная обработка запросов
- ✅ Полная типизация через Pydantic
- ✅ Безопасное хранение API ключей
- ✅ Современный веб-интерфейс с темной темой
- ✅ Поддержка ProxyAPI для работы в России
- ✅ Готовность к production развертыванию

## 🚀 Быстрый старт

### 1. Установка зависимостей

```bash
# Создайте виртуальное окружение
python -m venv venv

# Активируйте его
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Установите зависимости
pip install -r requirements.txt
```

**Примечание:** ChromeDriver установится автоматически при первом использовании Selenium. Убедитесь, что у вас установлен Google Chrome или Chromium.
```

### 2. Настройка конфигурации

Создайте файл `.env` в корне проекта (скопируйте `env.example`):

```env
OPENAI_API_KEY=sk-your-api-key-here
OPENAI_MODEL=gpt-4o-mini
SELENIUM_HEADLESS=true
HISTORY_LIMIT=20
```

Для работы в России через ProxyAPI:

```env
OPENAI_API_KEY=your-proxyapi-key
OPENAI_BASE_URL=https://api.proxyapi.ru/openai/v1
```

### 2.5. Подготовка данных конкурентов (опционально)

Создайте скриншоты сайтов конкурентов:

```bash
# Автоматически (требует активированного venv)
python scripts/capture_screenshots.py
```

Или добавьте скриншоты вручную в папку `data/`:
- Motionlab (https://motionlab.me)
- Bureau Gorbunov (https://bureau.ru)
- Depot (https://depot.wpf.is)
- Sber Design (https://www.sberdesign.ru)

Подробнее: [data/README.md](data/README.md)

### 3. Запуск приложения

```bash
python run.py
```

Откройте браузер и перейдите на `http://localhost:8000`

## 📁 Структура проекта

```
.
├── backend/              # Backend код
│   ├── config.py        # Конфигурация
│   ├── schemas.py       # Pydantic схемы
│   ├── services.py      # Сервисы (OpenAI, Parser, History)
│   └── main.py          # FastAPI приложение
├── frontend/            # Frontend
│   ├── index.html       # Главная страница
│   └── static/          # Статические файлы
│       ├── style.css    # Стили
│       └── script.js    # JavaScript
├── data/                # Данные конкурентов
├── requirements.txt     # Зависимости
├── run.py              # Точка входа
├── build.py            # Сборка desktop приложения
└── README.md           # Документация
```

## 🔧 API Эндпоинты

### POST /analyze_text
Анализ текста конкурента

**Запрос:**
```json
{
  "text": "Текст для анализа...",
  "competitor_name": "Компания X"
}
```

### POST /analyze_image
Анализ изображения (дизайна/лендинга)

**Запрос:**
- `image_url` - URL изображения
- `file` - Загруженный файл
- `competitor_name` - Название конкурента

### POST /parse_demo
Парсинг и анализ сайта конкурента

**Запрос:**
```json
{
  "url": "https://example.com",
  "competitor_name": "Компания X"
}
```

### GET /history
Получение истории последних запросов

### DELETE /history
Очистка истории запросов

Подробнее см. [docs.md](docs.md)

## 🛠️ Технологический стек

- **FastAPI** - веб-фреймворк
- **OpenAI GPT-4o-mini** - анализ текста/изображений
- **Selenium** - парсинг веб-сайтов
- **Pydantic** - валидация данных
- **Uvicorn** - ASGI сервер
- **HTML5 + CSS3 + Vanilla JS** - фронтенд

## 📦 Сборка desktop приложения

Для сборки исполняемого файла:

```bash
pip install pyinstaller pyqt6
python build.py
```

Исполняемый файл будет в папке `dist/`

## 📖 Документация

- [QUICKSTART.md](QUICKSTART.md) - Быстрый старт за 10 минут
- [ARCHITECTURE.md](ARCHITECTURE.md) - Архитектура системы
- [docs.md](docs.md) - API документация с примерами
- [PUBLISH.md](PUBLISH.md) - Инструкция по публикации на GitHub

## 🔒 Безопасность

- API ключи хранятся в `.env` файле
- `.env` добавлен в `.gitignore`
- Валидация всех входных данных через Pydantic
- Защита от инъекций через параметризованные запросы

## 🤝 Вклад в проект

1. Форкните репозиторий
2. Создайте ветку для новой функции
3. Внесите изменения
4. Создайте Pull Request

## 📝 Лицензия

MIT License

## 👤 Автор

Создано в рамках курса "Промт-инжиниринг 3.0"

---

**Проект полностью готов к использованию! 🚀**

