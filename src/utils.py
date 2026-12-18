import json
import logging
import os
from typing import Any

os.makedirs("logs", exist_ok=True)

logger = logging.getLogger("utils")
logger.setLevel(logging.DEBUG)
file_handler = logging.FileHandler("logs/utils.log", mode="w", encoding="utf-8")
file_formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
file_handler.setFormatter(file_formatter)
logger.addHandler(file_handler)


def get_transactions_from_json(file_path: str) -> list[dict[str, Any]]:
    """Принимает путь к JSON-файлу и возвращает список словарей с транзакциями."""
    if not os.path.exists(file_path):
        logger.warning(f"Файл не найден по пути: {file_path}")
        return []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
            if isinstance(data, list):
                logger.info(f"Успешно загружено {len(data)} транзакций из файла {file_path}")
                return data
            logger.warning(f"Данные в файле {file_path} не являются списком")
            return []
    except (json.JSONDecodeError, OSError) as exc:
        logger.error(f"Ошибка при чтении файла {file_path}: {exc}")
        return []
