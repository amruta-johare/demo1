# Kohonen SOM applied for small heart-disease style dataset
import numpy as np
from sklearn.preprocessing import StandardScaler

# Example mini heart data: [age,chol,restbp,maxhr], target 0/1 (just for checking)
data = np.array([
 [63,233,145,150],
 [37,250,130,187],
 [41,204,130,172],
 [56,236,120,178],
 [57,354,120,163]
])
X = StandardScaler().fit_transform(data)

rows,cols = 4,4
epochs=200
w = np.random.randn(rows,cols,X.shape[1])

def som_train(w,X):
    for t in range(epochs):
        lr = 0.5*(1 - t/epochs)
        sigma = max(rows,cols)/2*(1 - t/epochs)
        for x in X:
            d = np.linalg.norm(w-x,axis=2)
            r,c = np.unravel_index(np.argmin(d),(rows,cols))
            for i in range(rows):
                for j in range(cols):
                    dist_sq=(i-r)**2+(j-c)**2
                    h=np.exp(-dist_sq/(2*sigma**2)) if sigma>0 else (1 if (i,j)==(r,c) else 0)
                    w[i,j]+=lr*h*(x-w[i,j])
    return w

w = som_train(w,X)
# map samples to neurons
for xi in X:
    d = np.linalg.norm(w - xi, axis=2)
    print("BMU:", np.unravel_index(np.argmin(d),(rows,cols)))
