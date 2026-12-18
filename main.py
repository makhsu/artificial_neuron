from forward_propagation import forward_propagation
from weight_generation import generate_weights_and_biases

# Network inputs and execution
inputs = [10, 20, 30]
weights, bias = generate_weights_and_biases()
outputs = forward_propagation(inputs, weights, bias)

print(outputs)
