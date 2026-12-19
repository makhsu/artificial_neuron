from forward_propagation import forward_propagation
from weight_generation import generate_weights_and_biases

# Set the inputs that will be passed into the network.
inputs = [10, 20, 30]

# Determine the layer_sizes.
layer_sizes = [len(inputs), 4, 5, 6, 7, 1]

# Generate the network's weights and biases.
weights, bias = generate_weights_and_biases(layer_sizes)

# Pass the inputs through the network.
outputs = forward_propagation(inputs, weights, bias)

# Display the final network outputs.
print(outputs)
