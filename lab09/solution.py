
import numpy as np


def make_hours() -> list[int]:
    """Создаёт вектор часов от 0 до 21 с шагом 3."""
    hours = np.arange(0, 22, 3)
    return hours.tolist()


def vector_report(values: list[float]) -> dict:
    """Возвращает информацию о векторе."""
    arr = np.array(values, dtype=float)

    return {
        "third": arr[2].item(),
        "last": arr[-1].item(),
        "middle": arr[2:6].tolist(),
        "every_second": arr[::2].tolist(),
        "reversed": arr[::-1].tolist()
    }


def change_vector(values: list[float]) -> list[float]:
    """Изменяет элементы независимой копии вектора."""
    arr = np.array(values).copy()

    arr[2:5] = 99
    arr[::2] = -1

    return arr.tolist()


def cap_above(
    values: list[float],
    limit: float
) -> list[float]:
    """Заменяет значения выше limit на limit."""
    arr = np.array(values).copy()

    mask = arr > limit
    arr[mask] = limit

    return arr.tolist()


def celsius_to_fahrenheit(
    values: list[float]
) -> list[float]:
    """Переводит температуру из Цельсия в Фаренгейт."""
    arr = np.array(values, dtype=float)

    fahrenheit = arr * 9 / 5 + 32

    return fahrenheit.tolist()

if __name__ == "__main__":
    print("Задание 1:")
    print(make_hours())

    print("\nЗадание 2:")
    print(vector_report([0, 3, 6, 9, 12, 15, 18, 21]))

    print("\nЗадание 3:")
    values = [10, 20, 30, 40, 50]
    print(change_vector(values))
    print("Исходный список:", values)

    print("\nЗадание 4:")
    print(cap_above([10, 20, 30, 40, 50], 25))

    print("\nЗадание 5:")
    print(celsius_to_fahrenheit([0, 10, 20, 30]))