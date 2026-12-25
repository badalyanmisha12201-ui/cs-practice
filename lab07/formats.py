
import csv
import json
import re


def csv_to_records(text: str) -> list[dict]:
    """Преобразует CSV-текст в список словарей."""
    if not text:
        return []

    reader = csv.DictReader(text.splitlines())
    return list(reader)


def convert_value(value: str):
    """Преобразует значение в соответствующий тип."""
    if value in ("true", "yes"):
        return True

    if value in ("false", "no"):
        return False

    if re.fullmatch(r"-?\d+", value):
        return int(value)

    if re.fullmatch(r"-?\d+\.\d+", value):
        return float(value)

    return value


def parse_settings(lines: list[str]) -> dict:
    """Разбирает простой YAML-подобный формат."""
    result = {}
    current_list = None

    for line in lines:
        # Удаляем комментарии
        line = line.split("#", 1)[0].rstrip()

        # Пропускаем пустые строки
        if not line.strip():
            continue

        stripped = line.strip()

        # Обрабатываем элементы списка
        if stripped.startswith("- "):
            if current_list is not None:
                value = stripped[2:].strip()
                result[current_list].append(
                    convert_value(value)
                )
            continue

        # Обрабатываем пары ключ: значение
        if ":" not in stripped:
            current_list = None
            continue

        key, value = stripped.split(":", 1)

        key = key.strip()
        value = value.strip()

        if not value:
            result[key] = []
            current_list = key
        else:
            result[key] = convert_value(value)
            current_list = None

    return result


def merge_by_key(
    rows: list[dict],
    extra: dict,
    key: str = "id"
) -> list[dict]:
    """Дополняет записи данными из справочника по ключу."""
    result = []

    for row in rows:
        new_row = row.copy()
        value = row.get(key)

        if value in extra:
            for field, extra_value in extra[value].items():
                if field not in new_row:
                    new_row[field] = extra_value

        result.append(new_row)

    return result


def records_to_json(records: list[dict]) -> str:
    """Преобразует список словарей в JSON."""
    return json.dumps(
        records,
        ensure_ascii=False,
        indent=2,
        sort_keys=True
    )
