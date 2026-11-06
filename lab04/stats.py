def parse_record(line: str) -> dict:
    parts = line.split(";")
    if len(parts) != 3:
        raise ValueError(f"нужно ровно 3 поля, получено {len(parts)}: {line!r}")
    city, temp, date = (p.strip() for p in parts)
    if not city or not date:
        raise ValueError(f"пустой город или дата: {line!r}")
    try:
        temp = float(temp.replace(',', '.'))
    except ValueError:
        raise ValueError(f"температура не число: {parts[1]!r}")
    return {"city": city, "temperature": temp, "date": date}


def read_valid(lines: list[str]) -> list[dict]:
    records = []
    for line in lines:
        if not line.strip():
            continue  # пустые строки пропускаем молча
        try:
            records.append(parse_record(line))
        except ValueError:
            continue  # негодную строку пропускаем
    return records


def _means(records: list[dict]) -> dict:
    total, count = {}, {}
    for r in records:
        total[r["city"]] = total.get(r["city"], 0) + r["temperature"]
        count[r["city"]] = count.get(r["city"], 0) + 1
    return {c: total[c] / count[c] for c in total}


def average_by_city(records: list[dict]) -> dict:
    return {c: round(m, 1) for c, m in _means(records).items()}


def warmest_city(records: list[dict]) -> str:
    means = _means(records)
    if not means:
        raise ValueError("нет записей")
    return min(means, key=lambda c: (-means[c], c))  # при равенстве — первый по алфавиту