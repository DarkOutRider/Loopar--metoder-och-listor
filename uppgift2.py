numbers = [1, 2, 4, 6, 8, 5, 2, 4, 5, 9, 0]

numbers_2 = []


for element in numbers:
    if element not in numbers_2:
        numbers_2.append(element)

numbers_2.sort()
print(numbers_2)