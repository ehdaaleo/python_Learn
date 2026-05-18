def multiplication_table(n):
    table = []

    for i in range(1, n + 1):
        row = []
        for j in range(1, i + 1):
            row.append(i * j)
        table.append(row)

    return table

print(multiplication_table(3))

import math

def calculate_area(shape, *args):
    shape = shape.lower()

    if shape == "t":  #
        base, height = args
        return 0.5 * base * height

    elif shape == "r":  
        width, height = args
        return width * height

    elif shape == "s": 
        side = args[0]
        return side * side

    elif shape == "c":  
        radius = args[0]
        return math.pi * radius ** 2

    else:
        return "Invalid shape"

print(calculate_area("t", 10, 7))
print(calculate_area("r", 10, 7))
print(calculate_area("s", 5))
print(calculate_area("c", 10))

def names_dictionary(names):
    result = {}

    for name in names:
        key = name[0].lower()

        if key not in result:
            result[key] = []

        result[key].append(name)

    return dict(sorted(result.items()))

names = ["ahmed", "fatma", "Ibrahim"]
print(names_dictionary(names))

def mario_pyramid(n):
    for i in range(1, n + 1):
        print("*" * i)
mario_pyramid(4)