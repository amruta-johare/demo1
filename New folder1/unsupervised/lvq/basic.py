import numpy as np

lr = 0.1
epochs = 20

def lvq_train(X, y, prototypes, proto_labels):
    for _ in range(epochs):
        for i in range(len(X)):
            x = X[i]
            label = y[i]

            dist = np.linalg.norm(prototypes - x, axis=1)
            j = np.argmin(dist)

            if proto_labels[j] == label:
                prototypes[j] += lr * (x - prototypes[j])   # move closer
            else:
                prototypes[j] -= lr * (x - prototypes[j])   # push away

    return prototypes

# Example (replace with exam dataset)
X = np.array([[1,1],[2,1],[8,9],[9,8]])
y = np.array([0,0,1,1])

prototypes = np.array([[1,1],[9,9]])
proto_labels = np.array([0,1])

updated = lvq_train(X, y, prototypes, proto_labels)
print(updated)
