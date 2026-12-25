
import csv
import io
import json
import re


def csv_to_records(text: str) -> list[dict]:
    """Преобразует CSV в список словарей."""
    if not text.strip():
        return []

    reader = csv.DictReader(
        io.StringIO(text),
        skipinitialspace=True
    )

    if reader.fieldnames is None:
        return []

    reader.fieldnames = [
        name.strip() for name in reader.fieldnames
    ]

    records = []

    for row in reader:
        cleaned = {
            key.strip(): value.strip() if value is not None else ""
            for key, value in row.items()
            if key is not None
        }
        records.append(cleaned)

    return records


def convert_value(value: str):
    """Преобразует строковое значение в нужный тип."""
    if value in ("true", "yes"):
        return True

    if value in ("false", "no"):
        return False

    if re.fullmatch(r"-?\d+", value):
        return int(value)

    if re.fullmatch(r"-?\d+[,.]\d+", value):
        return float(value.replace(",", "."))

    return value


def parse_settings(lines: list[str]) -> dict:
    """Разбирает простой YAML-подобный формат."""
    result = {}
    current_list = None

    for line in lines:
        line = line.split("#", 1)[0].rstrip()

        if not line.strip():
            continue

        stripped = line.strip()

        if stripped.startswith("- "):
            if current_list is not None:
                result[current_list].append(
                    convert_value(stripped[2:].strip())
                )
            continue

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
    """Дополняет записи данными из справочника."""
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
