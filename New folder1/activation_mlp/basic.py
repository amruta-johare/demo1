import numpy as np

def sigmoid(x):
    return 1 / (1 + np.exp(-x))

def dsigmoid(x):
    return sigmoid(x) * (1 - sigmoid(x))

def relu(x):
    return np.maximum(0, x)

def drelu(x):
    return (x > 0).astype(float)

def tanh(x):
    return np.tanh(x)

def dtanh(x):
    return 1 - np.tanh(x)**2

def softmax(x):
    exp = np.exp(x - np.max(x))
    return exp / exp.sum()

# Features (dummy dataset)
X = np.array([
    [0.1, 0.2],
    [0.2, 0.1],
    [0.8, 0.9],
    [0.9, 0.8]
])

# Labels (binary or multi-class)
y = np.array([
    [0, 1],
    [0, 1],
    [1, 0],
    [1, 0]
])

class MLP:

    def __init__(self, input_size, hidden_size, output_size, activation):
        self.w1 = np.random.randn(input_size, hidden_size)
        self.b1 = np.zeros((1, hidden_size))
        self.w2 = np.random.randn(hidden_size, output_size)
        self.b2 = np.zeros((1, output_size))

        # Activation selection
        self.act = activation
        self.act_deriv = {
            'sigmoid': dsigmoid,
            'relu': drelu,
            'tanh': dtanh
        }[activation]

    def forward(self, X):
        self.z1 = X.dot(self.w1) + self.b1
        self.a1 = {
            'sigmoid': sigmoid,
            'relu': relu,
            'tanh': tanh
        }[self.act](self.z1)

        self.z2 = self.a1.dot(self.w2) + self.b2
        self.output = softmax(self.z2)

        return self.output

    def backward(self, X, y, lr=0.1):
        m = len(X)
        
        # Output layer gradient
        dz2 = (self.output - y) / m
        dw2 = self.a1.T.dot(dz2)
        db2 = np.sum(dz2, axis=0, keepdims=True)

        # Hidden layer gradient
        dz1 = dz2.dot(self.w2.T) * self.act_deriv(self.z1)
        dw1 = X.T.dot(dz1)
        db1 = np.sum(dz1, axis=0)

        # Update weights
        self.w1 -= lr * dw1
        self.b1 -= lr * db1
        self.w2 -= lr * dw2
        self.b2 -= lr * db2

    def loss(self, y_pred, y_true):
        return -np.sum(y_true * np.log(y_pred + 1e-8))

def train_model(activation):
    mlp = MLP(input_size=2, hidden_size=4, output_size=2, activation=activation)

    losses = []

    for epoch in range(300):
        y_pred = mlp.forward(X)
        loss = mlp.loss(y_pred, y)
        mlp.backward(X, y, lr=0.1)
        losses.append(loss)

    return losses[-1]

act_list = ['sigmoid', 'relu', 'tanh']
results = {}

for act in act_list:
    final_loss = train_model(act)
    results[act] = final_loss

print("Activation Loss Comparison:")
for k, v in results.items():
    print(k, ":", v)
