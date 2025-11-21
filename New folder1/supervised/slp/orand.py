import numpy as np

def step(x):
    return np.where(x >= 0, 1, 0)

def sigmoid(x):
    return 1 / (1 + np.exp(-x))

class Perceptron:

    def __init__(self, lr=0.1, epochs=100):
        self.lr = lr
        self.epochs = epochs

    def fit(self, X, y):
        self.w = np.zeros(X.shape[1])
        self.b = 0

        for _ in range(self.epochs):
            for xi, target in zip(X, y):
                output = step(np.dot(xi, self.w) + self.b)
                error = target - output

                # Weight update
                self.w += self.lr * error * xi
                self.b += self.lr * error

    def predict(self, X):
        return step(np.dot(X, self.w) + self.b)

X = np.array([
    [0, 0],
    [0, 1],
    [1, 0],
    [1, 1]
])

# AND gate output
y = np.array([0, 0, 0, 1])

model = Perceptron(lr=0.1, epochs=20)
model.fit(X, y)

print("Predictions:")
for inp in X:
    print(inp, "->", model.predict(inp))

###############################

import numpy as np

# Training data (OR function)
X = np.array([[0,0],[0,1],[1,0],[1,1]])
y = np.array([0,1,1,1])

weights = np.zeros(2)
bias = 0
lr = 0.1

def step(x):
    return 1 if x >= 0 else 0

for epoch in range(20):
    for i in range(len(X)):
        net = np.dot(weights, X[i]) + bias
        pred = step(net)
        error = y[i] - pred

        weights += lr * error * X[i]
        bias += lr * error

print("Weights:", weights)
print("Bias:", bias)
print("Prediction for [1,1]:", step(np.dot(weights, [1,1]) + bias))
