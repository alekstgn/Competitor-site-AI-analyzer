@echo off
REM Скрипт для создания скриншотов конкурентов (Windows)
echo.
echo ========================================
echo   Создание скриншотов конкурентов
echo ========================================
echo.

REM Проверка виртуального окружения
if exist "..\venv\Scripts\activate.bat" (
    echo Активирую виртуальное окружение...
    call ..\venv\Scripts\activate.bat
) else (
    echo ВНИМАНИЕ: Виртуальное окружение не найдено!
    echo Убедитесь, что вы находитесь в корне проекта.
    pause
    exit /b 1
)

REM Запуск скрипта
echo.
echo Запускаю скрипт создания скриншотов...
echo.
python capture_screenshots.py

echo.
echo Готово!
pause

