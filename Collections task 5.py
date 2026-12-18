# Collections task 5

user_input = input("Введите строку: ")

vowels = "аеёиоуыэюяaeiouy"
punctuation = ".,!?;:-—–()[]{}\"'«»…"
counts = {
    "гласные": 0,
    "согласные": 0,
    "цифры": 0,
    "пунктуация": 0,
}

for char in user_input.lower():
    if char in vowels:
        counts["гласные"] += 1
    elif char.isalpha():
        counts["согласные"] += 1
    elif char.isdigit():
        counts["цифры"] += 1
    elif char in punctuation:
        counts["пунктуация"] += 1

print(counts)