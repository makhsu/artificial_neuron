import random

# Generate weights and biases for a network.
def generate_weights_and_biases(layer_sizes):

    # Store the weights and biases for every layer.
    weights = []
    bias = []

    # Iterate through every layer, excluding the input layer.
    for layer_index in range(1, len(layer_sizes)):

        # Store the weights and biases for the current layer.
        weights_layer = []
        bias_layer = []

        # Iterate through every neuron in the current layer.
        for neuron_index in range(layer_sizes[layer_index]):

            # Store the weights belonging to this neuron.
            numbers = []

            # Generate one weight for each previous-layer output.
            for weights_index in range(layer_sizes[layer_index - 1]):
                number = random.random()
                numbers.append(number)

            # Add this neuron's weights to the current layer.
            weights_layer.append(numbers)

            # Generate this neuron's bias.
            number = random.random()
            bias_layer.append(number)

        # Add the completed layer to the network.
        weights.append(weights_layer)
        bias.append(bias_layer)

    # Return all network weights and biases.
    return weights, bias
