# Collections task 4

list1 = ["Andy", "Bob", "Mary"]
list2 = ["Stepan", "Bob", "Anna"]
list3 = ["Alex", "Mary", "Stepan"]

result = []
for sublist in (list1, list2, list3):
    for item in sublist:
        if item not in result:
            result.append(item)

print(result) 