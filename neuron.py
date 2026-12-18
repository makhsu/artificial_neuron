# Neuron function
def process_neuron(inputs, weights, bias):

    weighted_sum = 0

    for input_value, weight in zip(inputs, weights):
        weighted_sum += input_value * weight

    weighted_sum += bias

    if weighted_sum < 0:
        output = 0
    else:
        output = weighted_sum

    return output

# 