import logging
import os

os.makedirs("logs", exist_ok=True)

logger = logging.getLogger("masks")
logger.setLevel(logging.DEBUG)
file_handler = logging.FileHandler("logs/masks.log", mode="w", encoding="utf-8")
file_formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
file_handler.setFormatter(file_formatter)
logger.addHandler(file_handler)


def get_mask_card_number(card_number: str) -> str:
    """Маскирует номер банковской карты в формате XXXX XX** **** XXXX."""
    cleaned_number = card_number.replace(" ", "")

    if len(cleaned_number) != 16:
        logger.error(f"Передан некорректный номер карты: {card_number}")
        return "Неверный формат номера карты"

    part1 = cleaned_number[:4]
    part2 = cleaned_number[4:6]
    part4 = cleaned_number[12:]

    masked = f"{part1} {part2}** **** {part4}"
    logger.info(f"Номер карты успешно замаскирован: {masked}")
    return masked


def get_mask_account(account_number: str) -> str:
    """Маскирует номер счета в формат **XXXX."""
    if len(account_number) < 4:
        logger.error(f"Передан некорректный номер счета: {account_number}")
        return "Неверный формат номера счета"

    last_four = account_number[-4:]
    masked = f"**{last_four}"
    logger.info(f"Номер счета успешно замаскирован: {masked}")
    return masked
