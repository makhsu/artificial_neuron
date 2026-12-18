import random

# Weight and bias generation
def generate_weights_and_biases():

    weights = []
    bias = []

    for layers in range(3):
        weights_layer = []
        bias_layer = []

        for neurons in range(3):
            numbers = []

            for weights_index in range(3):
                number = random.random()
                numbers.append(number)

            weights_layer.append(numbers)

            number = random.random()
            bias_layer.append(number)

        weights.append(weights_layer)
        bias.append(bias_layer)

    return weights, bias
