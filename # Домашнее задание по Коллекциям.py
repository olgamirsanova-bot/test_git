# Домашнее задание по Коллекциям: task 1
user_input = input("Введите строку: ")

counts = {} #пустой словарь-накопитель
for char in user_input:  # перебираем каждый символ строки
    if char in counts:   # символ уже встречался?
        counts[char] = counts[char] + 1   # если Да, то увеличиваем счетчик на 1
    else:
        counts[char] = 1                  # если Иначе, то создаем ключ со значением 1

print(counts)