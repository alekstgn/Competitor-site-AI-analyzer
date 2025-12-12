"""
Скрипт для автоматического создания скриншотов сайтов конкурентов
"""
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

# Список конкурентов с альтернативными URL
COMPETITORS = [
    {
        "name": "Motionlab",
        "type": "Студия моушена",
        "url": "https://motionlab.me",
        "alt_urls": ["https://www.motionlab.me", "http://motionlab.me"]  # Альтернативные URL
    },
    {
        "name": "Bureau_Gorbunov",
        "type": "Дизайн-агентство",
        "url": "https://bureau.ru",
        "alt_urls": ["https://www.bureau.ru", "http://bureau.ru"]
    },
    {
        "name": "Depot",
        "type": "Дизайн-студия",
        "url": "https://depot.wpf.is",
        "alt_urls": ["https://www.depot.wpf.is", "http://depot.wpf.is"]
    },
    {
        "name": "Sber_Design",
        "type": "Корпоративный дизайн",
        "url": "https://www.sberdesign.ru",
        "alt_urls": ["https://sberdesign.ru", "http://www.sberdesign.ru"]
    }
]


def create_screenshot(url: str, output_path: Path, wait_time: int = 5, max_retries: int = 2, alt_urls: list = None):
    """
    Создание скриншота сайта с повторными попытками
    
    Args:
        url: URL сайта
        output_path: Путь для сохранения скриншота
        wait_time: Время ожидания загрузки страницы (секунды)
        max_retries: Максимальное количество повторных попыток
        alt_urls: Список альтернативных URL для попытки
    """
    driver = None
    urls_to_try = [url]
    if alt_urls:
        urls_to_try.extend(alt_urls)
    
    for url_to_try in urls_to_try:
        for attempt in range(max_retries + 1):
            driver = None
            try:
                if attempt > 0:
                    print(f"   🔄 Повторная попытка {attempt}/{max_retries}...")
                    time.sleep(3)  # Пауза перед повторной попыткой
                
                if url_to_try != url:
                    print(f"📸 Пробую альтернативный URL: {url_to_try}")
                else:
                    print(f"📸 Создаю скриншот: {url}")
                
                # Настройка Chrome с увеличенными таймаутами
                chrome_options = Options()
                chrome_options.add_argument("--headless")
                chrome_options.add_argument("--no-sandbox")
                chrome_options.add_argument("--disable-dev-shm-usage")
                chrome_options.add_argument("--disable-gpu")
                chrome_options.add_argument("--window-size=1920,1080")
                chrome_options.add_argument("--start-maximized")
                chrome_options.add_argument("--disable-blink-features=AutomationControlled")
                chrome_options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36")
                
                # Увеличенные таймауты
                chrome_options.page_load_strategy = 'normal'
                
                # Создание драйвера
                service = Service(ChromeDriverManager().install())
                driver = webdriver.Chrome(service=service, options=chrome_options)
                driver.set_page_load_timeout(30)  # 30 секунд на загрузку страницы
                driver.implicitly_wait(10)  # Неявное ожидание элементов
                
                # Загрузка страницы
                print(f"   ⏳ Загружаю страницу...")
                driver.get(url_to_try)
                
                # Ожидание загрузки
                print(f"   ⏳ Жду загрузки контента ({wait_time} сек)...")
                time.sleep(wait_time)
                
                # Попытка дождаться загрузки основного контента
                try:
                    WebDriverWait(driver, 15).until(
                        EC.presence_of_element_located((By.TAG_NAME, "body"))
                    )
                    print(f"   ✅ Страница загружена")
                except Exception as e:
                    print(f"   ⚠️  Предупреждение: не удалось дождаться полной загрузки: {e}")
                
                # Дополнительное ожидание для загрузки динамического контента
                time.sleep(3)
                
                # Прокрутка страницы для загрузки ленивого контента
                try:
                    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                    time.sleep(2)
                    driver.execute_script("window.scrollTo(0, 0);")
                    time.sleep(1)
                except:
                    pass
                
                # Создание скриншота
                output_path.parent.mkdir(parents=True, exist_ok=True)
                driver.save_screenshot(str(output_path))
                
                # Проверка, что файл создан
                if output_path.exists() and output_path.stat().st_size > 0:
                    file_size_kb = output_path.stat().st_size / 1024
                    print(f"✅ Скриншот сохранен: {output_path} ({file_size_kb:.1f} KB)")
                    if driver:
                        driver.quit()
                    return True
                else:
                    raise Exception("Файл скриншота не создан или пуст")
                
            except Exception as e:
                error_msg = str(e)
                
                # Более понятные сообщения об ошибках
                if "ERR_CONNECTION_TIMED_OUT" in error_msg or "timeout" in error_msg.lower():
                    error_desc = "Таймаут соединения (сайт не отвечает или медленно загружается)"
                elif "ERR_NAME_NOT_RESOLVED" in error_msg or "name not resolved" in error_msg.lower():
                    error_desc = "DNS ошибка (домен не найден или недоступен)"
                elif "ERR_CONNECTION_REFUSED" in error_msg:
                    error_desc = "Соединение отклонено (сайт недоступен)"
                else:
                    error_desc = error_msg[:100]  # Первые 100 символов ошибки
                
                if driver:
                    try:
                        driver.quit()
                    except:
                        pass
                
                if attempt < max_retries:
                    print(f"   ❌ Ошибка: {error_desc}")
                    print(f"   🔄 Повторю попытку через 3 секунды...")
                else:
                    # Если это не последний URL в списке, пробуем следующий
                    if url_to_try != urls_to_try[-1]:
                        print(f"   ❌ Не удалось загрузить {url_to_try}")
                        print(f"   🔄 Пробую следующий URL...")
                        break  # Выходим из цикла попыток, пробуем следующий URL
                    else:
                        print(f"   ❌ Не удалось создать скриншот после всех попыток")
                        print(f"   💡 Причина: {error_desc}")
                        print(f"   💡 Рекомендация: Проверьте доступность сайта вручную или создайте скриншот вручную")
    
    return False


def main():
    """Основная функция"""
    print("🚀 Начинаю создание скриншотов конкурентов...\n")
    
    data_dir = Path("data")
    data_dir.mkdir(exist_ok=True)
    
    successful = 0
    failed = 0
    skipped = 0
    
    for i, competitor in enumerate(COMPETITORS, 1):
        name = competitor["name"]
        url = competitor["url"]
        comp_type = competitor["type"]
        alt_urls = competitor.get("alt_urls", [])
        
        print(f"\n[{i}/{len(COMPETITORS)}] {name} ({comp_type})")
        print(f"   URL: {url}")
        if alt_urls:
            print(f"   Альтернативные URL: {', '.join(alt_urls)}")
        
        # Создаем имя файла
        filename = f"{name}_screenshot.png"
        output_path = data_dir / filename
        
        # Пропускаем, если файл уже существует
        if output_path.exists() and output_path.stat().st_size > 0:
            print(f"⏭️  Скриншот уже существует: {output_path}")
            skipped += 1
            continue
        
        # Создаем скриншот с увеличенным временем ожидания
        if create_screenshot(url, output_path, wait_time=8, max_retries=2, alt_urls=alt_urls):
            successful += 1
        else:
            failed += 1
        
        # Небольшая пауза между запросами
        if i < len(COMPETITORS):
            time.sleep(2)
    
    # Итоговая статистика
    print("\n" + "="*50)
    print("📊 ИТОГИ:")
    print(f"   ✅ Успешно: {successful}")
    print(f"   ❌ Ошибки: {failed}")
    print(f"   ⏭️  Пропущено: {skipped}")
    print("="*50)
    
    if successful > 0:
        print(f"\n✨ {successful} скриншот(ов) создано в папке data/")
    
    if failed > 0:
        print(f"\n⚠️  {failed} скриншот(ов) не удалось создать.")
        print("   Вы можете создать их вручную (см. data/HOW_TO_ADD_SCREENSHOTS.md)")
    
    print("\n💡 Совет: Скриншоты можно анализировать через веб-интерфейс приложения!")


if __name__ == "__main__":
    main()

