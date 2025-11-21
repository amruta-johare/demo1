import numpy as np

def hopfield_train(X):
    n = X.shape[1]
    W = np.zeros((n,n))

    for x in X:
        W += np.outer(x, x)
    np.fill_diagonal(W, 0)
    return W

def hopfield_recall(W, x, steps=5):
    x = x.copy()
    for _ in range(steps):
        x = np.sign(W @ x)
    return x

# Training patterns
X = np.array([
    [1,-1,1,-1],
    [-1,1,-1,1]
])

W = hopfield_train(X)
print("Weights:\n", W)

test = np.array([1,1,1,-1])
print("Recalled:", hopfield_recall(W, test))
########################33
import numpy as np

def hopfield_train(X):
    X = np.array(X)
    n = X.shape[1]
    W = np.zeros((n,n))
    for x in X:
        W += np.outer(x, x)
    np.fill_diagonal(W, 0)
    return W

def hopfield_recall(W, x, steps=5):
    x = np.array(x)
    for _ in range(steps):
        x = np.sign(W @ x)
    return x.tolist()

# Example dataset A, B, C (vectors)
X_raw = ["A","B","C"]
enc = one_hot_encode(X_raw)
X = [enc[i] for i in X_raw]

W = hopfield_train(X)
print(hopfield_recall(W, X[0]))
