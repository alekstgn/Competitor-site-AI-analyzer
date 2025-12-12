# 📸 Как добавить скриншоты конкурентов

## 🚀 Быстрый способ (автоматически)

### Windows:
```bash
# Из корня проекта
scripts\capture_screenshots.bat
```

### Linux/Mac:
```bash
# Из корня проекта
chmod +x scripts/capture_screenshots.sh
./scripts/capture_screenshots.sh
```

### Или напрямую через Python:
```bash
# Активируйте виртуальное окружение
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# Запустите скрипт
python scripts/capture_screenshots.py
```

## 📋 Что делает скрипт:

1. Открывает каждый сайт конкурента в headless Chrome
2. Ждет полной загрузки страницы (8 секунд)
3. Создает скриншот в разрешении 1920x1080
4. Сохраняет в папку `data/` с именами:
   - `Motionlab_screenshot.png`
   - `Bureau_Gorbunov_screenshot.png`
   - `Depot_screenshot.png`
   - `Sber_Design_screenshot.png`

## 🖐️ Ручной способ

Если автоматический скрипт не работает, создайте скриншоты вручную:

### Способ 1: Через DevTools браузера

1. Откройте сайт конкурента в Chrome/Firefox
2. Нажмите **F12** (откроется DevTools)
3. Нажмите **Ctrl+Shift+M** (Device Toolbar)
4. Выберите размер: **Desktop 1920x1080**
5. Нажмите **Ctrl+Shift+P** (Command Palette)
6. Введите: **"Capture screenshot"**
7. Сохраните файл в папку `data/` с именем `{Название}_screenshot.png`

### Способ 2: Через расширения браузера

Используйте расширения типа:
- **Full Page Screen Capture** (Chrome)
- **Fireshot** (Firefox/Chrome)
- **Awesome Screenshot** (Chrome)

### Способ 3: Через системные инструменты

- **Windows**: Win+Shift+S (Snipping Tool)
- **Mac**: Cmd+Shift+4
- **Linux**: Print Screen или инструменты вроде Flameshot

## ✅ Проверка

После создания скриншотов проверьте:

1. Файлы находятся в папке `data/`
2. Имена файлов соответствуют формату: `{Название}_screenshot.png`
3. Разрешение скриншотов: 1920x1080 или выше
4. Формат файлов: PNG (рекомендуется) или JPG

## 🎯 Список конкурентов

| Компания | URL | Имя файла |
|----------|-----|-----------|
| Motionlab | https://motionlab.me | `Motionlab_screenshot.png` |
| Bureau Gorbunov | https://bureau.ru | `Bureau_Gorbunov_screenshot.png` |
| Depot | https://depot.wpf.is | `Depot_screenshot.png` |
| Sber Design | https://www.sberdesign.ru | `Sber_Design_screenshot.png` |

## 💡 Использование скриншотов

После создания скриншотов вы можете:

1. **Анализировать через веб-интерфейс:**
   - Откройте http://localhost:8000
   - Перейдите на вкладку "Анализ изображения"
   - Загрузите скриншот
   - Получите анализ дизайна, цветовой палитры, потенциала анимации

2. **Использовать URL напрямую:**
   - В разделе "Парсинг сайта" введите URL конкурента
   - Система автоматически создаст скриншот и проанализирует

## 🆘 Проблемы?

**Скрипт не запускается:**
- Убедитесь, что виртуальное окружение активировано
- Проверьте, что установлены все зависимости: `pip install -r requirements.txt`
- Убедитесь, что Chrome/Chromium установлен

**ChromeDriver не найден:**
- ChromeDriver установится автоматически при первом использовании Selenium
- Убедитесь, что установлен Google Chrome или Chromium
- Или установите ChromeDriver вручную с [официального сайта](https://chromedriver.chromium.org/)

**Скриншоты не создаются:**
- Проверьте интернет-соединение
- Убедитесь, что сайты доступны
- Попробуйте увеличить время ожидания в скрипте (параметр `wait_time`)

---

**Готово!** Теперь у вас есть скриншоты для анализа конкурентов! 🎉

