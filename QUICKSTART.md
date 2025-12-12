# 🚀 Быстрый старт

5 шагов до запуска за 10 минут

## Шаг 1: Установка зависимостей (2 минуты)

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

## Шаг 2: Установка ChromeDriver (автоматически)

**ChromeDriver устанавливается автоматически** при первом использовании Selenium (при запуске парсинга или скрипта создания скриншотов).

Убедитесь только, что у вас установлен **Google Chrome** или **Chromium**.

Если возникнут проблемы, установите ChromeDriver вручную с [официального сайта](https://chromedriver.chromium.org/).

## Шаг 3: Настройка API ключа (2 минуты)

Создайте файл `.env` в корне проекта:

```env
OPENAI_API_KEY=sk-your-api-key-here
```

Получите ключ на [platform.openai.com](https://platform.openai.com/api-keys)

**Для работы в России:**
```env
OPENAI_API_KEY=your-proxyapi-key
OPENAI_BASE_URL=https://api.proxyapi.ru/openai/v1
```

## Шаг 4: Подготовка данных (2 минуты)

### Автоматическое создание скриншотов:

```bash
# Активируйте виртуальное окружение
venv\Scripts\activate  # Windows

# Запустите скрипт для создания скриншотов
python scripts/capture_screenshots.py
```

Скрипт автоматически создаст скриншоты сайтов конкурентов:
- Motionlab (https://motionlab.me)
- Bureau Gorbunov (https://bureau.ru)
- Depot (https://depot.wpf.is)
- Sber Design (https://www.sberdesign.ru)

### Или добавьте данные вручную:

Создайте папку `data/` и добавьте туда:
- PDF-отчеты конкурентов
- Изображения лендингов
- Скриншоты сайтов

Или используйте URL для парсинга напрямую через веб-интерфейс.

## Шаг 5: Запуск (1 минута)

```bash
python run.py
```

Откройте браузер: **http://localhost:8000** 🎉

## ✅ Готово!

Теперь вы можете:
- 📝 Анализировать тексты конкурентов
- 🖼️ Анализировать изображения и дизайн
- 🌐 Парсить и анализировать сайты
- 📊 Просматривать историю анализов

## 🆘 Проблемы?

**Ошибка: "OPENAI_API_KEY не установлен"**
- Проверьте, что файл `.env` создан в корне проекта
- Убедитесь, что ключ указан правильно

**Ошибка: "ChromeDriver not found"**
- Убедитесь, что установлен Google Chrome или Chromium
- ChromeDriver установится автоматически при первом использовании
- Или установите ChromeDriver вручную с [официального сайта](https://chromedriver.chromium.org/)

**Ошибка: "Module not found"**
- Убедитесь, что виртуальное окружение активировано
- Запустите: `pip install -r requirements.txt`

---

**Нужна помощь?** См. [README.md](README.md) или [ARCHITECTURE.md](ARCHITECTURE.md)

