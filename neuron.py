def neuron(input_1, input_2, weight_1, weight_2, bias):

    weighted_input_1 = input_1 * weight_1
    weighted_input_2 = input_2 * weight_2

    weighted_sum = weighted_input_1 + weighted_input_2 + bias

    if weighted_sum < 0:
        output = 0
    else:
        output = weighted_sum

    return output

print(neuron(2, 3, 4, 5, 7))
print(neuron(3, -3, 4, -5, -7))
print(neuron(8, 5, -2, -3, 5))