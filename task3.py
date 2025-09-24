"""
Уявіть, що вам на технічному інтерв'ю дають наступну задачу, яку треба розв'язати за допомогою купи.

Є декілька мережевих кабелів різної довжини, їх потрібно об'єднати по два за раз в один кабель, використовуючи з'єднувачі, у порядку, який призведе до найменших витрат. Витрати на з'єднання двох кабелів дорівнюють їхній сумі довжин, а загальні витрати дорівнюють сумі з'єднання всіх кабелів.

Завдання полягає в тому, щоб знайти порядок об'єднання, який мінімізує загальні витрати.

--- тобто треба з’єднати спочатку всі найдешевші кабелі, або найкоротші в нашому випадку.

Алгоритм:
1. Помістити всі довжини кабелів у мінімальну купу
2. Поки в купі більше одного елемента:
   - Витягти два найменших елементи
   - З'єднати їх (додати до загальних витрат)
   - Помістити результат назад у купу
3. Повернути загальні витрати
"""

import heapq


def min_cost_to_connect_cables(cables):
    """
    Обчислює мінімальні витрати на з'єднання кабелів.
    """
    if not cables or len(cables) <= 1:
        return 0
    
    # Створюємо мінімальну купу з довжин кабелів
    heap = cables.copy()
    heapq.heapify(heap)
    
    total_cost = 0
    
    # Поки в купі більше одного кабелю
    while len(heap) > 1:
        # Витягуємо два найкоротших кабелі
        first = heapq.heappop(heap)
        second = heapq.heappop(heap)
        
        # Витрати на з'єднання цих двох кабелів
        connection_cost = first + second
        total_cost += connection_cost
        
        # Поміщаємо об'єднаний кабель назад у купу
        heapq.heappush(heap, connection_cost)
    
    return total_cost


def min_cost_with_detailed_steps(cables):
    """
    Обчислює мінімальні витрати з детальним виводом кожного кроку.
    """
    if not cables or len(cables) <= 1:
        return 0, []
    
    heap = cables.copy()
    heapq.heapify(heap)
    
    total_cost = 0
    steps = []
    step_number = 1
    
    print(f"Початковий стан: кабелі довжиною {sorted(cables)}")
    print(f"Купа: {heap}")
    print()
    
    while len(heap) > 1:
        # Витягуємо два найкоротших кабелі
        first = heapq.heappop(heap)
        second = heapq.heappop(heap)
        
        # Витрати на з'єднання
        connection_cost = first + second
        total_cost += connection_cost
        
        # Зберігаємо інформацію про крок
        step_info = {
            'step': step_number,
            'cable1': first,
            'cable2': second,
            'connection_cost': connection_cost,
            'total_cost_so_far': total_cost
        }
        steps.append(step_info)
        
        print(f"Крок {step_number}:")
        print(f"  З'єднуємо кабелі довжиною {first} та {second}")
        print(f"  Вартість з'єднання: {connection_cost}")
        print(f"  Загальна вартість поки що: {total_cost}")
        
        # Поміщаємо об'єднаний кабель назад у купу
        heapq.heappush(heap, connection_cost)
        print(f"  Стан купи після додавання: {sorted(heap)}")
        print()
        
        step_number += 1
    
    print(f"Підсумкова мінімальна вартість: {total_cost}")
    return total_cost, steps


def validate_algorithm():
    """
    Тестування алгоритму на різних прикладах.
    """
    test_cases = [
        # (кабелі, очікувана_вартість, опис)
        ([4, 3, 2, 6], 29, "Тест 1. Простий приклад"),
        ([1, 2, 3, 4, 5], 33, "Тест 2. Послідовні числа"),
        ([10, 20, 30], 90, "Тест 3. Три кабелі"),
        ([1, 1, 1, 1], 8, "Тест 4. Однакові кабелі"),
        ([100], 0, "Тест 5. Один кабель"),
        ([], 0, "Тест 6. Порожній список"),
        ([5, 5, 10, 10], 60, "Тест 7. Парні довжини"), # 5+5=10, 10+10=20, 10+20=30; 10+20+30=60
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 173, "Тест 8. Багато кабелів") 
    ]
    
    print("Тестування алгоритму\n")
    
    for i, (cables, expected, description) in enumerate(test_cases, 1):
        result = min_cost_to_connect_cables(cables)
        status = "+" if result == expected else "-"
        print(f"Тест {i}: {description}")
        print(f"  Кабелі: {cables}")
        print(f"  Результат: {result}, Очікувалось: {expected} {status}")
        print()


if __name__ == "__main__":
    print("Розв'язання задачі про з'єднання кабелів\n")
    
    test_cases = [
        # (кабелі, очікувана_вартість, опис)
        ([4, 3, 2, 6], 29, "Тест 1. Простий приклад"),
        ([1, 2, 3, 4, 5], 33, "Тест 2. Послідовні числа"),
        ([10, 20, 30], 90, "Тест 3. Три кабелі"),
        ([1, 1, 1, 1], 8, "Тест 4. Однакові кабелі"),
        ([100], 0, "Тест 5. Один кабель"),
        ([], 0, "Тест 6. Порожній список"),
        ([5, 5, 10, 10], 60, "Тест 7. Парні довжини"), # 5+5=10, 10+10=20, 10+20=30; 10+20+30=60
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 173, "Тест 8. Багато кабелів") 
    ]
    
    print("Тестування алгоритму\n")
    
    for i, (cables, expected, description) in enumerate(test_cases, 1):
        print(f"--------------------------------------")
        print(f"Тест {i}: {description}")
        
        min_cost_with_detailed_steps(cables)
        print(f"Очікувана вартість: {expected}")
   

