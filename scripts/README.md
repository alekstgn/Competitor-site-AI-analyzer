# 📜 Скрипты

Вспомогательные скрипты для работы с проектом.

## capture_screenshots.py

Автоматическое создание скриншотов сайтов конкурентов.

### Использование:

```bash
# Активируйте виртуальное окружение
venv\Scripts\activate  # Windows
# или
source venv/bin/activate  # Linux/Mac

# Запустите скрипт
python scripts/capture_screenshots.py
```

### Что делает скрипт:

1. Открывает каждый сайт конкурента в headless Chrome
2. Ждет загрузки страницы
3. Создает скриншот в формате PNG
4. Сохраняет в папку `data/`

### Список конкурентов:

- Motionlab (https://motionlab.me)
- Bureau Gorbunov (https://bureau.ru)
- Depot (https://depot.wpf.is)
- Sber Design (https://www.sberdesign.ru)

### Требования:

- Установленный Chrome/Chromium
- Selenium и webdriver-manager (уже в requirements.txt)
- Интернет-соединение

### Альтернатива (ручное создание):

Если скрипт не работает, вы можете создать скриншоты вручную:

1. Откройте сайт конкурента в браузере
2. Нажмите F12 (DevTools)
3. Выберите Device Toolbar (Ctrl+Shift+M)
4. Выберите размер экрана (например, Desktop 1920x1080)
5. Сделайте скриншот (Ctrl+Shift+P → "Capture screenshot")
6. Сохраните в `data/` с именем `{Название}_screenshot.png`

