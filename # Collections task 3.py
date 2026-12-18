# Collections task 3

numbers = [1, 2, 1, 1, 3, 4, 5, 5, 9, 10, 11, 11, 12, 13]

result = []

for item in numbers:
    if item not in result:
        result.append(item)

print(result)