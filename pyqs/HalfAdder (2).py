# HALF ADDER using Perceptron Logic Gates

# Step Activation
def step(x):
    return 1 if x >= 0 else 0

# Generic Perceptron
def perceptron(weights, bias, x1, x2):
    total = weights[0] * x1 + weights[1] * x2 + bias
    return step(total)

# Logic Gates using Perceptrons
def AND(x1, x2):
    return perceptron([1, 1], -1.5, x1, x2)

def OR(x1, x2):
    return perceptron([1, 1], -0.5, x1, x2)

def XOR(x1, x2):
    # XOR = (A OR B) AND (NOT(A AND B))
    a = OR(x1, x2)
    b = AND(x1, x2)
    return AND(a, 1 - b)

# HALF ADDER
def half_adder(x1, x2):
    S = XOR(x1, x2)
    C = AND(x1, x2)
    return S, C

print("Truth Table: HALF ADDER")
print("X1 X2 | SUM CARRY")
for x1 in [0, 1]:
    for x2 in [0, 1]:
        s, c = half_adder(x1, x2)
        print(x1, x2, "|", s, c)
