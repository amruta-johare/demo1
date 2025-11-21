#initialize inputs and weights
weights=weights.T
learning_rate=0.5
num_clusters=weights.shape[0]

def euclidean_distance(a,b):
  return np.sum((a-b)**2)

def update_weights(weights,input_vec,winner,lr):
  for i in range(len(input_vec)):
    weights[winner][i]=weights[winner][i]+lr*(input_vec[i]-weights[winner][i])
  return weights

#print initial weights

for epoch in range(10):
  for x in inputs:
    distances=np.array([euclidean_distance(x,weights[i]) for i in range(num_clusters)])
    winner=np.argmin(distances)
    # print input vector(x), distances, winner+1

    weights=update_weights(weights,x,winner,learning_rate)
    # print updated weights as weights[winner]
import numpy as np

#print final weights as weights
X = np.array([
    [1.0, 1.0],
    [1.2, 0.8],
    [0.8, 1.2],   # Class 0

    [4.0, 4.0],
    [4.2, 3.8],
    [3.8, 4.2]    # Class 1
])