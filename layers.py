from neuron import process_neuron

# Calculate the outputs for every neuron in a layer.
def process_layer(inputs, weights, biases):

    # Store the outputs for the current layer.
    outputs = []

    # Iterate through each neuron's weights in the layer.
    for neuron_index in range(len(weights)):

            # Calculate this neuron's output from the inputs, weights, and bias.
            output = process_neuron(
                inputs,
                weights[neuron_index],
                biases[neuron_index]
            )

            # Add this neuron's output to the layer's outputs.
            outputs.append(output)
        

    # Return the outputs from all neurons in this layer.
    return outputs
