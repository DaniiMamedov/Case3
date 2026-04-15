import random

def solve_case_3():
    # 1. Настройка входных данных
    try:
        n = int(input("Введите размерность массива N: "))
    except ValueError:
        print("Ошибка: введите целое число.")
        return

    # Заполняем массив случайными числами от -50 до 50
    a = [random.randint(-50, 50) for _ in range(n)]
    print(f"Сформированный массив: {a}")

    if n < 2:
        print("Массив слишком мал для поиска элементов между минимумом и максимумом.")
        return

    # 2. Поиск индексов минимального и максимального элементов
    # Если их несколько, возьмем первые вхождения
    min_idx = a.index(min(a))
    max_idx = a.index(max(a))

    print(f"Минимальный элемент: {a[min_idx]} (индекс {min_idx})")
    print(f"Максимальный элемент: {a[max_idx]} (индекс {max_idx})")

    # 3. Определение границ (кто из них идет раньше)
    start = min(min_idx, max_idx)
    end = max(min_idx, max_idx)

    # 4. Нахождение суммы отрицательных элементов между ними
    negative_sum = 0
    elements_between = a[start + 1 : end] # Срез элементов строго МЕЖДУ

    for x in elements_between:
        if x < 0:
            negative_sum += x

    # 5. Вывод результата
    print(f"Элементы между ними: {elements_between}")
    print(f"Сумма отрицательных элементов между мин и макс: {negative_sum}")

if __name__ == "__main__":
    solve_case_3()