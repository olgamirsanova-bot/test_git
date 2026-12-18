# Домашнее задание по Коллекциям: task 2
user_input = input("Введите строку: ")

words = user_input.split()          # разбивает строку по пробелам
reversed_words = words[::-1]        # срез с шагом -1 переворачивает список
result = " ".join(reversed_words)   # склеивает слова обратно в строку через пробел

print(result)