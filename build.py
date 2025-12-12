"""
Скрипт для сборки desktop приложения через PyInstaller
Требует: pip install pyinstaller pyqt6
"""
import PyInstaller.__main__
import sys
from pathlib import Path

def build_app():
    """Сборка desktop приложения"""
    
    # Параметры для PyInstaller
    args = [
        'run.py',
        '--name=competitionmonitor',
        '--onefile',
        '--windowed',  # Без консоли (для GUI)
        '--add-data=frontend;frontend',  # Включаем frontend
        '--add-data=backend;backend',  # Включаем backend
        '--hidden-import=uvicorn.lifespan.on',
        '--hidden-import=uvicorn.lifespan.off',
        '--hidden-import=uvicorn.protocols.http.auto',
        '--hidden-import=uvicorn.protocols.websockets.auto',
        '--hidden-import=uvicorn.loops.auto',
        '--collect-all=selenium',
        '--collect-all=webdriver_manager',
    ]
    
    # Если нужна консоль для отладки, закомментируйте --windowed
    # и раскомментируйте следующую строку:
    # args.append('--console')
    
    print("Начинаю сборку приложения...")
    print("Это может занять несколько минут...")
    
    try:
        PyInstaller.__main__.run(args)
        print("\n✅ Сборка завершена успешно!")
        print("Исполняемый файл находится в папке dist/")
    except Exception as e:
        print(f"\n❌ Ошибка при сборке: {e}")
        sys.exit(1)


if __name__ == "__main__":
    # Проверяем наличие PyInstaller
    try:
        import PyInstaller
    except ImportError:
        print("❌ PyInstaller не установлен!")
        print("Установите его: pip install pyinstaller")
        sys.exit(1)
    
    build_app()

