from layers import process_layer

# Pass the inputs through each layer of the network.
def forward_propagation(inputs, weights, biases):

    # Iterate through each layer's weights and biases.
    for layer_index in range(len(weights)):

            # Calculate the outputs for the current layer.
            output = process_layer(
                inputs,
                weights[layer_index],
                biases[layer_index]
            )

            # Use this layer's outputs as the next layer's inputs.
            inputs = output
            
    # Return the outputs from the final layer.
    return output
