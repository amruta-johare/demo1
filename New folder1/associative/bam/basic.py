import numpy as np

def bam_train(X, Y):
    X, Y = np.array(X), np.array(Y)
    W = np.zeros((X.shape[1], Y.shape[1]))
    for x, y in zip(X, Y):
        W += np.outer(x, y)
    return W

def bam_recall(W, x):
    y = np.sign(np.array(x) @ W)
    x2 = np.sign(y @ W.T)
    return x2, y

# Example Eng ↔ Hindi
X_raw = ["A","B","C"]
Y_raw = ["अ","ब","क"]

ex = one_hot_encode(X_raw)
ey = one_hot_encode(Y_raw)

X = [ex[i] for i in X_raw]
Y = [ey[i] for i in Y_raw]

W = bam_train(X, Y)
print(bam_recall(W, X[0]))

def one_hot_encode(data):
    unique = list(set(data))
    m = len(unique)
    enc = {}
    for i, item in enumerate(unique):
        vec = [0]*m
        vec[i] = 1
        enc[item] = vec
    return enc
