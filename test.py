import random


weights = []
bias = []

for x in range(3):
    numbers = []

    for y in range(3):
        number = random.random()
        number = round(number, 3)
        numbers.append(number)
    
    weights.append(numbers)

    number = random.random()
    number = round(number, 3)
    bias.append(number)

print(weights)
print(bias)