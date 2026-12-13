def neuron(input_1, input_2, weight_1, weight_2, bias):

    weighted_input_1 = input_1 * weight_1
    weighted_input_2 = input_2 * weight_2

    weighted_sum = weighted_input_1 + weighted_input_2 + bias

    if weighted_sum < 0:
        output = 0
    else:
        output = weighted_sum

    return output

results = []

neurons = [
    [4, 5, 7],
    [6, -9, -5]
]

for neuron_parameters in neurons:

    output = neuron(2, 3, neuron_parameters[0], neuron_parameters[1], neuron_parameters[2])

    results.append(output)

print(results)