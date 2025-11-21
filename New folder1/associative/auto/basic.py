import numpy as np

def auto_associative_train(X):
    X = np.array(X)
    W = np.zeros((X.shape[1], X.shape[1]))
    for x in X:
        x = np.array(x).reshape(-1,1)
        W += x @ x.T
    np.fill_diagonal(W, 0)
    return W

def recall(W, x):
    x = np.array(x)
    for _ in range(3):
        x = np.sign(W @ x)
    return x.tolist()

def one_hot_encode(data):
    unique = list(set(data))
    m = len(unique)
    enc = {}
    for i, item in enumerate(unique):
        vec = [0]*m
        vec[i] = 1
        enc[item] = vec
    return enc

# EXAMPLE (English → English)
X_raw = ["A","B","C"]
enc = one_hot_encode(X_raw)
X = [enc[i] for i in X_raw]

W = auto_associative_train(X)
print(recall(W, X[0]))

