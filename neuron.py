#\ [y=f\left(\sum_{i=1}^{n}x_iw_i+b\right) \]\to 

#variables

#inputs recieved by the neuron
#eventually these values will come from data, such as images or text
inputs = [10, 20, 30]

#weights corresponding to each input
#these influence how strongly the input is influencing the neuron
weights = [0.5, 0.2, 0.1]

#the bias belonging to the neuron, it is an adjustable parater which influences output
bias = 2

#neuron function
#defines a reusable function that calculates the ouput of a neuron
def neuron(inputs, weights, bias):

    #this initiliases the weighted_sum to be zero before adding the input/weight products
    #if we didnt initialise, py wouldnt know what value to add to
    weighted_sum = 0

    #pair each input with correspoding weight and iterate through pairs
    for input_value, weight in zip(inputs, weights):

        #adds current input weight product to the accumulated sum
        weighted_sum += input_value * weight

    #adds the bias to the sum after accumulating the input/wegiht product
    weighted_sum += bias

    #ReLU function, sets negative outputs to zero
    #allows for non-linear function (NOT SURE WHY YET)
    if weighted_sum < 0:
        output = 0
    else:
        output = weighted_sum

    #returns calculated ouput to where function was called
    #allowing for hte use of the neurons ouput elsewhere
    return output

print(neuron(inputs, weights, bias))