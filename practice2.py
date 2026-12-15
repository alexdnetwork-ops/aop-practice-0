
# Завдання 1. Сортування бульбашкою

def bubble_sort(arr):
    numbers = arr.copy()  # Створюємо копію списку
    n = len(numbers)

    # Перебираємо елементи списку
    for i in range(n - 1):
        for j in range(n - 1 - i):

            # Якщо сусідні числа стоять неправильно, міняємо їх місцями
            if numbers[j] > numbers[j + 1]:
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]

    return numbers


# Завдання 2. Бінарний пошук

def binary_search(arr, target):
    left = 0
    right = len(arr) - 1

    # Поки є частина списку для пошуку
    while left <= right:
        mid = (left + right) // 2

        # Якщо знайшли потрібне число
        if arr[mid] == target:
            return mid

        # Якщо шукане число більше, шукаємо справа
        elif arr[mid] < target:
            left = mid + 1

        # Якщо шукане число менше, шукаємо зліва
        else:
            right = mid - 1

    # Якщо число не знайшли
    return -1


# Завдання 3. Обхід графа вшир (BFS)

def bfs(graph, start):
    # Перевіряємо, чи є початкова вершина у графі
    if start not in graph:
        return []

    visited = set()  # Відвідані вершини
    queue = [start]  # Черга для обходу
    visited.add(start)

    result = []

    # Поки черга не порожня
    while len(queue) > 0:
        vertex = queue.pop(0)  # Беремо першу вершину з черги
        result.append(vertex)

        # Перевіряємо сусідів поточної вершини
        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return result


# Запуск усіх трьох завдань
if __name__ == '__main__':

    # Перевірка сортування
    numbers = [34, 10, 98, 20, 76]
    sorted_numbers = bubble_sort(numbers)

    print(f"Завдання 1: {sorted_numbers}")

    # Перевірка бінарного пошуку
    idx_76 = binary_search(sorted_numbers, 76)
    idx_50 = binary_search(sorted_numbers, 50)

    print(f"Завдання 2: індекс 76 => {idx_76}; індекс 50 => {idx_50}")

    # Створюємо граф у вигляді списку суміжності
    graph = {
        'A': ['B', 'C'],
        'B': ['D', 'E'],
        'C': ['F'],
        'D': [],
        'E': ['F'],
        'F': []
    }

    # Обходимо граф, починаючи з вершини A
    bfs_result = bfs(graph, 'A')

    print(f"Завдання 3: {bfs_result}")
