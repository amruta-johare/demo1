# FULL ADDER using Perceptron Logic Gates

# Step Activation
def step(x):
    return 1 if x >= 0 else 0

# Generic Perceptron
def perceptron(weights, bias, inputs):
    total = sum(weights[i] * inputs[i] for i in range(len(inputs))) + bias
    return step(total)

# Logic Gates
def AND(x1, x2):
    return perceptron([1, 1], -1.5, [x1, x2])

def OR(x1, x2):
    return perceptron([1, 1], -0.5, [x1, x2])

def XOR(x1, x2):
    temp1 = OR(x1, x2)
    temp2 = AND(x1, x2)
    return AND(temp1, 1 - temp2)

# FULL ADDER
def full_adder(a, b, cin):
    # SUM = XOR(XOR(a,b), cin)
    s1 = XOR(a, b)
    Sum = XOR(s1, cin)

    # CARRY = majority(a,b,cin)
    c1 = AND(a, b)
    c2 = AND(b, cin)
    c3 = AND(a, cin)
    Carry = OR(OR(c1, c2), c3)

    return Sum, Carry

# Truth Table
print("\nTruth Table: FULL ADDER")
print("A B Cin | Sum Carry")
for a in [0, 1]:
    for b in [0, 1]:
        for cin in [0, 1]:
            S, C = full_adder(a, b, cin)
            print(a, b, cin, "|", S, C)
