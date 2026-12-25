
import numpy as np


# ==========================================
# ЗАДАНИЕ 1. Создание векторов и матриц
# ==========================================

hours = np.arange(0, 22, 3)

line = np.linspace(0, 1, 5)

zeros = np.zeros(6, dtype=int)

unknown_table = np.full((2, 3), -1)

identity = np.eye(3, dtype=int)

print("ЗАДАНИЕ 1")
print("hours:", hours)
print("shape:", hours.shape)
print("ndim:", hours.ndim)
print("size:", hours.size)
print("dtype:", hours.dtype)

print("line:", line)
print("zeros:", zeros)
print("unknown_table:\n", unknown_table)
print("identity:\n", identity)


# ==========================================
# ЗАДАНИЕ 2. Индексы и срезы вектора
# ==========================================

third_hour = hours[2]

last_hour = hours[-1]

hours_2_to_5 = hours[2:6]

every_second_hour = hours[::2]

reversed_hours = hours[::-1]

print("\nЗАДАНИЕ 2")
print("Третий элемент:", third_hour)
print("Последний элемент:", last_hour)
print("Элементы с индексами 2-5:", hours_2_to_5)
print("Каждый второй элемент:", every_second_hour)
print("В обратном порядке:", reversed_hours)


# ==========================================
# ЗАДАНИЕ 3. Строки и столбцы таблицы
# ==========================================

temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18]
])

second_row_third_column = temperatures[1, 2]

first_row = temperatures[0, :]

last_column = temperatures[:, -1]

first_two_without_first_column = temperatures[:2, 1:]

central_fragment = temperatures[0:2, 1:3]

print("\nЗАДАНИЕ 3")
print("Форма:", temperatures.shape)
print("Число измерений:", temperatures.ndim)
print("Число элементов:", temperatures.size)

print("Вторая строка, третий столбец:",
      second_row_third_column)

print("Первая строка:", first_row)
print("Последний столбец:", last_column)

print("Первые две строки без первого столбца:")
print(first_two_without_first_column)

print("Центральный фрагмент:")
print(central_fragment)
print("Форма центрального фрагмента:",
      central_fragment.shape)


# ==========================================
# ЗАДАНИЕ 4. Прямоугольные срезы
# ==========================================

matrix = np.arange(1, 26).reshape(5, 5)

first_three_rows = matrix[:3, :]
last_two_rows = matrix[-2:, :]
first_two_columns = matrix[:, :2]
middle_fragment = matrix[1:4, 2:5]
bottom_right_block = matrix[-2:, -2:]

print("\nЗАДАНИЕ 4")
print("Исходная матрица:")
print(matrix)

print("Первые три строки:")
print(first_three_rows)
print("Форма:", first_three_rows.shape)

print("Последние две строки:")
print(last_two_rows)
print("Форма:", last_two_rows.shape)

print("Первые два столбца:")
print(first_two_columns)
print("Форма:", first_two_columns.shape)

print("Фрагмент строк 1-3 и столбцов 2-4:")
print(middle_fragment)
print("Форма:", middle_fragment.shape)

print("Правый нижний блок 2x2:")
print(bottom_right_block)
print("Форма:", bottom_right_block.shape)


# ==========================================
# ЗАДАНИЕ 5. Изменение массива с помощью срезов
# ==========================================

changed_hours = hours.copy()

# Копия нужна, чтобы изменения не затрагивали исходный массив.
changed_hours[2:5] = 99
changed_hours[::2] = -1

print("\nЗАДАНИЕ 5")
print("Изменённый hours:", changed_hours)
print("Исходный hours:", hours)


changed_matrix = matrix.copy()

changed_matrix[1, :] = 0
changed_matrix[:, -1] = -1
changed_matrix[1:4, 1:4] = 100

print("Изменённая матрица:")
print(changed_matrix)

print("Исходная матрица:")
print(matrix)


# ==========================================
# ЗАДАНИЕ 6. Изменение формы массива
# ==========================================

numbers = np.arange(12)

table = numbers.reshape(3, 4)

transposed = table.T

print("\nЗАДАНИЕ 6")
print("numbers:", numbers)
print("Форма numbers:", numbers.shape)

print("table:")
print(table)
print("Форма table:", table.shape)

print("transposed:")
print(transposed)
print("Форма transposed:", transposed.shape)

# reshape(3, 4) работает, потому что 3 * 4 = 12.
# reshape(5, 3) вызовет ошибку, потому что 5 * 3 = 15,
# а исходный массив содержит только 12 элементов.
# Итоги практической работы:
# Изучены создание массивов NumPy, индексация,
# срезы, изменение элементов и формы массивов.