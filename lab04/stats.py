def parse_record(line: str) -> dict: """ Разбирает строку формата "город;температура;дата" в словарь. Вызывает ValueError, если строка некорректна. """ parts = line.split(";")
# Проверяем, что полей ровно 3
if len(parts) != 3:
    raise ValueError("Неверное количество полей в строке")

city, temp_str, date = parts

# Проверяем, что город и дата не пустые
if not city.strip() or not date.strip():
    raise ValueError("Пустой город или дата")

# Пробуем преобразовать температуру в число
try:
    temp = float(temp_str)
except ValueError:
    # Если не получилось, вызываем свою ошибку с понятным сообщением
    raise ValueError("Температура не является числом")

return {"city": city, "temp": temp, "date": date}def read_valid(lines: list[str]) -> list[dict]: """ Разбирает строки журнала, пропуская пустые и негодные строки. """ valid_records = [] for line in lines: # Пустые строки пропускаем молча if not line.strip(): continue
    try:
        record = parse_record(line)
        valid_records.append(record)
    except ValueError:
        # Негодные строки просто пропускаем, программа не падает
        pass
        
return valid_recordsdef average_by_city(records: list[dict]) -> dict: """ Считает среднюю температуру по каждому городу, округляя до десятых. """ sums = {} counts = {}
for record in records:
    city = record["city"]
    temp = record["temp"]
    sums[city] = sums.get(city, 0) + temp
    counts[city] = counts.get(city, 0) + 1
    
averages = {}
for city in sums:
    # Округляем до одного знака после запятой
    averages[city] = round(sums[city] / counts[city], 1)
    
return averagesdef warmest_city(records: list[dict]) -> str: """ Возвращает город с наибольшей средней температурой. При равенстве — первый по алфавиту. """ averages = average_by_city(records) if not averages: return ""
# Сортируем ключи (города) по алфавиту, чтобы при равенстве температур 
# функция max() вернула первый попавшийся (т.е. первый по алфавиту)
sorted_cities = sorted(averages.keys())

return max(sorted_cities, key=lambda city: averages[city])