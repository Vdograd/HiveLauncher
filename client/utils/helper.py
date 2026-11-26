from os import path
from pathlib import Path
import locale
import ctypes


def path_project(number: int) -> str:
    """Определяет директорию запуска

    Args:
        number: Индетификатор запуска приложения

    Returns:
        Директория файла main.py

    Raises:
        FileNotFoundError: Не найдена директория main.py
        ValueError: Неверный индетификатор запуска
    """

    internal = path.join(path.dirname(path.abspath("main.py")), '_internal')
    default = path.join(path.dirname(path.abspath("main.py")))
    if number == 0:
        if path.exists(internal):
            return internal
        else:
            raise FileNotFoundError("Internal directory not found.")
    elif number == 1:
        if path.exists(default):
            return default
        else:
            raise FileNotFoundError("Main directory not found.")
    else:
        raise ValueError("Invalid number value. Must be 0 or 1.")

def user_directory() -> Path:
    """Определяет home директорию пользователя

    Returns:
        Home-директория текущего пользователя
    """

    return Path.home()

def get_lang_system() -> str:
    """Поиск системного языка.

    Returns:
        ru, если установлен Русский, иначе en
    """

    try:
        user32 = ctypes.windll.kernel32
        lang_id = user32.GetSystemDefaultUILanguage()

        if lang_id == 1049:
            return "ru"
        else:
            return "en"

    except Exception:
        try:
            system_locale = locale.windows_locale.get(
                ctypes.windll.kernel32.GetSystemDefaultLCID(),
                ''
            )

            if system_locale and system_locale.startswith('ru_'):
                return "ru"
            return "en"

        except Exception:
            return "ru"
