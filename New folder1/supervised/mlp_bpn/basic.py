import numpy as np

# XOR data
X = np.array([[0,0],[0,1],[1,0],[1,1]])
y = np.array([[0],[1],[1],[0]])

# weights
w1 = np.random.randn(2,2)
b1 = np.zeros((1,2))
w2 = np.random.randn(2,1)
b2 = np.zeros((1,1))

lr = 0.1

def sigmoid(x):
    return 1/(1+np.exp(-x))

def dsigmoid(x):
    return x*(1-x)

for epoch in range(10000):
    # forward
    h = sigmoid(np.dot(X, w1) + b1)
    o = sigmoid(np.dot(h, w2) + b2)

    # backprop
    error = y - o
    d_o = error * dsigmoid(o)

    error_h = d_o.dot(w2.T)
    d_h = error_h * dsigmoid(h)

    w2 += h.T.dot(d_o)*lr
    b2 += np.sum(d_o, axis=0, keepdims=True)*lr
    w1 += X.T.dot(d_h)*lr
    b1 += np.sum(d_h, axis=0, keepdims=True)*lr

print("Output after training:")
print(o)
