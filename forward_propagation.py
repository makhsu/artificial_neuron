from layers import process_layer

def forward_propagation(inputs, weights, biases):

    for layer_index in range(len(weights)):

            output = process_layer(
                inputs,
                weights[layer_index],
                biases[layer_index]
            )

            inputs = output
            
    return output