from neuron import process_neuron

def process_layer(inputs, weights, biases):
    outputs = []

    for neuron_index in range(len(weights)):

            output = process_neuron(
                inputs,
                weights[neuron_index],
                biases[neuron_index]
            )

            outputs.append(output)
        

    return outputs