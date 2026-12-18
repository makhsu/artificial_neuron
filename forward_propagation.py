from neuron import neuron

# Forward propagation
def forward_propagation(inputs, weights, bias):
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

    return outputs
