# 📚 API Документация

Полная документация API эндпоинтов с примерами

## Базовый URL

```
http://localhost:8000
```

## Эндпоинты

### POST /analyze_text

Анализ текста конкурента

**Запрос:**
```bash
curl -X POST "http://localhost:8000/analyze_text" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Текст для анализа...",
    "competitor_name": "Компания X"
  }'
```

**Python:**
```python
import requests

response = requests.post(
    "http://localhost:8000/analyze_text",
    json={
        "text": "Текст для анализа...",
        "competitor_name": "Компания X"
    }
)

result = response.json()
print(result)
```

**Ответ:**
```json
{
  "competitor_name": "Компания X",
  "analysis_type": "text",
  "timestamp": "2024-12-12T15:30:00",
  "result": {
    "summary": "Краткое резюме...",
    "key_points": ["пункт 1", "пункт 2"],
    "tone": "формальный",
    "target_audience": "B2B компании",
    "strengths": ["сильная сторона 1"],
    "weaknesses": ["слабая сторона 1"],
    "design_score": 7.5,
    "animation_potential": 8.0,
    "recommendations": ["рекомендация 1"]
  },
  "design_score": 7.5,
  "animation_potential": 8.0
}
```

---

### POST /analyze_image

Анализ изображения (дизайна/лендинга)

**Запрос (URL):**
```bash
curl -X POST "http://localhost:8000/analyze_image" \
  -F "image_url=https://example.com/image.jpg" \
  -F "competitor_name=Компания X"
```

**Запрос (файл):**
```bash
curl -X POST "http://localhost:8000/analyze_image" \
  -F "file=@/path/to/image.jpg" \
  -F "competitor_name=Компания X"
```

**Python:**
```python
import requests

# С URL
response = requests.post(
    "http://localhost:8000/analyze_image",
    data={
        "image_url": "https://example.com/image.jpg",
        "competitor_name": "Компания X"
    }
)

# Или с файлом
with open("image.jpg", "rb") as f:
    response = requests.post(
        "http://localhost:8000/analyze_image",
        files={"file": f},
        data={"competitor_name": "Компания X"}
    )

result = response.json()
print(result)
```

**Ответ:**
```json
{
  "competitor_name": "Компания X",
  "analysis_type": "image",
  "timestamp": "2024-12-12T15:30:00",
  "result": {
    "visual_style": "Современный минималистичный дизайн",
    "color_palette": ["#667eea", "#764ba2", "#ffffff"],
    "typography": "Sans-serif, крупный кегль",
    "layout": "Одноколоночный, центрированный",
    "design_score": 8.5,
    "animation_potential": 9.0,
    "user_experience_score": 8.0,
    "strengths": ["сильная сторона 1"],
    "weaknesses": ["слабая сторона 1"],
    "recommendations": ["рекомендация 1"]
  },
  "design_score": 8.5,
  "animation_potential": 9.0,
  "visual_style": "Современный минималистичный дизайн",
  "color_palette": ["#667eea", "#764ba2", "#ffffff"],
  "user_experience_score": 8.0
}
```

---

### POST /parse_demo

Парсинг и анализ сайта конкурента

**Запрос:**
```bash
curl -X POST "http://localhost:8000/parse_demo" \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://example.com",
    "competitor_name": "Компания X"
  }'
```

**Python:**
```python
import requests

response = requests.post(
    "http://localhost:8000/parse_demo",
    json={
        "url": "https://example.com",
        "competitor_name": "Компания X"
    }
)

result = response.json()
print(result)
```

**Ответ:**
```json
{
  "competitor_name": "Компания X",
  "analysis_type": "parse",
  "timestamp": "2024-12-12T15:30:00",
  "result": {
    "url": "https://example.com",
    "title": "Заголовок страницы",
    "meta_description": "Описание страницы",
    "screenshot_path": "data/screenshot_Компания X.png",
    "analysis": {
      "summary": "Краткое резюме...",
      "key_points": ["пункт 1", "пункт 2"],
      "design_score": 7.5,
      "animation_potential": 8.0
    }
  },
  "design_score": 7.5,
  "animation_potential": 8.0
}
```

---

### GET /history

Получение истории последних запросов

**Запрос:**
```bash
curl "http://localhost:8000/history"
```

**Python:**
```python
import requests

response = requests.get("http://localhost:8000/history")
result = response.json()

print(f"Всего записей: {result['total']}")
for item in result['history']:
    print(f"{item['competitor_name']} - {item['analysis_type']}")
```

**Ответ:**
```json
{
  "history": [
    {
      "competitor_name": "Компания X",
      "analysis_type": "text",
      "timestamp": "2024-12-12T15:30:00",
      "result": {...},
      "design_score": 7.5,
      "animation_potential": 8.0
    }
  ],
  "total": 1
}
```

---

### DELETE /history

Очистка истории запросов

**Запрос:**
```bash
curl -X DELETE "http://localhost:8000/history"
```

**Python:**
```python
import requests

response = requests.delete("http://localhost:8000/history")
result = response.json()

print(result)  # {"message": "История очищена"}
```

**Ответ:**
```json
{
  "message": "История очищена"
}
```

---

### GET /health

Проверка здоровья приложения

**Запрос:**
```bash
curl "http://localhost:8000/health"
```

**Ответ:**
```json
{
  "status": "ok",
  "service": "AI-анализатор конкурентов"
}
```

---

## Коды ошибок

- `200` - Успешный запрос
- `400` - Неверный запрос (валидация)
- `500` - Внутренняя ошибка сервера

## Примеры ошибок

```json
{
  "detail": "OPENAI_API_KEY не установлен"
}
```

```json
{
  "detail": "Необходимо указать image_url или image_base64"
}
```

---

**Подробнее:** [README.md](README.md) | [ARCHITECTURE.md](ARCHITECTURE.md)

