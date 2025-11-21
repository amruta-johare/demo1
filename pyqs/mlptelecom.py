import math
import random

def sigmoid(x): return 1/(1+math.exp(-x))
def dsigmoid(x): return x*(1-x)

# Random weights
w1=[[random.random() for _ in range(4)] for _ in range(3)]  # 4→3 hidden
w2=[random.random() for _ in range(3)]                     # 3→1 output
lr=0.1

# Dataset example
data=[
    [45,10,50,800,1],
    [30,5,20,400,0],
    [65,20,70,1200,1]
]

for epoch in range(3000):
    for d in data:
        x=d[:4]; y=d[4]
        h=[sigmoid(sum(x[j]*w1[i][j] for j in range(4))) for i in range(3)]
        o=sigmoid(sum(h[i]*w2[i] for i in range(3)))

        # backprop
        eo=(y-o)*dsigmoid(o)
        eh=[eo*w2[i]*dsigmoid(h[i]) for i in range(3)]

        for i in range(3):
            w2[i]+=lr*eo*h[i]
            for j in range(4):
                w1[i][j]+=lr*eh[i]*x[j]

sample=[50,12,40,900]
h=[sigmoid(sum(sample[j]*w1[i][j] for j in range(4))) for i in range(3)]
o=sigmoid(sum(h[i]*w2[i] for i in range(3)))
print("Churn Probability =", o)


###################3
# Supervised training - example telecom-like tiny dataset
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
from sklearn.linear_model import LogisticRegression

# Example dataset: 4 features (age, tenure_months, monthly_usage, complaints), target churn 0/1
data = {
 'age':[25,45,30,50,23,40,60,35],
 'tenure':[2,12,6,24,1,36,48,8],
 'usage':[200,150,300,100,400,250,50,320],
 'complaints':[0,2,1,3,0,1,4,2],
 'churn':[1,0,0,0,1,0,1,0]
}
df = pd.DataFrame(data)

X = df[['age','tenure','usage','complaints']].values
y = df['churn'].values

# simple scaling
from sklearn.preprocessing import StandardScaler
X = StandardScaler().fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.3,random_state=1)

# Logistic Regression (in-built)
model = LogisticRegression()
model.fit(X_train,y_train)
pred = model.predict(X_test)
print("Logistic acc:", accuracy_score(y_test,pred))
print(classification_report(y_test,pred))

# Manual single-layer perceptron (binary)
def train_perceptron(X,y,lr=0.1,epochs=50):
    w = np.zeros(X.shape[1])
    b = 0
    for _ in range(epochs):
        for xi, yi in zip(X,y):
            z = np.dot(w,xi)+b
            out = 1 if z>=0 else 0
            e = yi - out
            w += lr*e*xi
            b += lr*e
    return w,b

w,b = train_perceptron(X_train,y_train,lr=0.01,epochs=100)
preds = [1 if np.dot(w,x)+b>=0 else 0 for x in X_test]
print("Perceptron acc:", accuracy_score(y_test,preds))
