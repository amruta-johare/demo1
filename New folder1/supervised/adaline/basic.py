import numpy as np

X = np.array([[0],[1]])
y = np.array([0,1])

weights = np.zeros(1)
bias = 0
lr = 0.1

for epoch in range(20):
    for i in range(len(X)):
        net = np.dot(weights, X[i]) + bias
        error = y[i] - net  # linear output
        weights += lr * error * X[i]
        bias += lr * error

print("Weights:", weights)
print("Bias:", bias)
