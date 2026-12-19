# Calculate a neuron's output from its inputs, weights, and bias.
def process_neuron(inputs, weights, bias):

    # Start the weighted sum at zero.
    weighted_sum = 0

    # Multiply each input by its corresponding weight and add the results.
    for input_value, weight in zip(inputs, weights):
        weighted_sum += input_value * weight

    # Add the neuron's bias to the weighted sum.
    weighted_sum += bias

    # Apply the ReLU activation function.
    if weighted_sum < 0:
        output = 0
    else:
        output = weighted_sum

    # Return this neuron's output.
    return output

#
