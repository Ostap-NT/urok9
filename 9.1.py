# Задание №1: Количество различных чисел
n = int(input())
numbers = list(map(int, input().split()))
# Используем множество для уникальных значений
unique_count = len(set(numbers))
print(unique_count)