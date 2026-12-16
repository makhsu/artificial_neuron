import random
#\ [y=f\left(\sum_{i=1}^{n}x_iw_i+b\right) \]\to 

inputs = [10, 20, 30]

weights = []

bias = []

weights_layer = []

bias_layer = []

#random weights / bias
for x in range(3):
    numbers = []

    for y in range(3):
        number = random.random()
        number = round(number, 3)
        numbers.append(number)
    
    weights_layer.append(numbers)

    number = random.random()
    number = round(number, 3)
    bias_layer.append(number)

weights.append(weights_layer)
bias.append(bias_layer)



#neuron function
def neuron(inputs, weights, bias):

    weighted_sum = 0

    for input_value, weight in zip(inputs, weights):
        weighted_sum += input_value * weight

    weighted_sum += bias

    if weighted_sum < 0:
        output = 0
    else:
        output = weighted_sum

    return output


for layer_index in range(len(weights)):

    outputs = []

    for neuron_index in range(len(weights[layer_index])):

        output = neuron(
            inputs,
        weights[layer_index][neuron_index],
        bias[layer_index][neuron_index]
        )

        outputs.append(output)

    inputs = outputs


print(outputs)