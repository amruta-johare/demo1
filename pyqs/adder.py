# Half adder using SLP (carry) and MLP (sum)
import numpy as np

X = np.array([[0,0],[0,1],[1,0],[1,1]])
AND = np.array([0,0,0,1])
OR  = np.array([0,1,1,1])
XOR = np.array([0,1,1,0])

# Perceptron training function (step)
def train_perceptron(X,y,lr=0.1,epochs=20):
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

w_and,b_and = train_perceptron(X,AND)
w_or,b_or = train_perceptron(X,OR)
print("AND preds:", [1 if np.dot(w_and,x)+b_and>=0 else 0 for x in X])
print("OR preds:",  [1 if np.dot(w_or,x)+b_or>=0 else 0 for x in X])

# MLP for XOR (sum) - one hidden layer, choose activation: 'sigmoid','tanh','relu'
def activation(z, name='sigmoid'):
    if name=='sigmoid': return 1/(1+np.exp(-z))
    if name=='tanh': return np.tanh(z)
    if name=='relu': return np.maximum(0,z)
def dact(a, name='sigmoid'):
    if name=='sigmoid': return a*(1-a)
    if name=='tanh': return 1 - a**2
    if name=='relu': return (a>0).astype(float)

def train_mlp(X,y,hidden=2,lr=0.1,epochs=500,act='sigmoid'):
    y = y.reshape(-1,1)
    w1 = np.random.randn(X.shape[1],hidden)
    b1 = np.zeros((1,hidden))
    w2 = np.random.randn(hidden,1)
    b2 = np.zeros((1,1))
    for _ in range(epochs):
        h = activation(X.dot(w1)+b1, act)
        o = 1/(1+np.exp(-(h.dot(w2)+b2)))  # output sigmoid for binary
        err = y - o
        d_o = err * o*(1-o)
        d_h = d_o.dot(w2.T) * dact(h, act)
        w2 += lr * h.T.dot(d_o)
        b2 += lr * np.sum(d_o, axis=0, keepdims=True)
        w1 += lr * X.T.dot(d_h)
        b1 += lr * np.sum(d_h, axis=0, keepdims=True)
    return w1,b1,w2,b2

for act in ['sigmoid','tanh','relu']:
    w1,b1,w2,b2 = train_mlp(X,XOR,act=act,epochs=2000,lr=0.1)
    h = activation(X.dot(w1)+b1, act)
    o = 1/(1+np.exp(-(h.dot(w2)+b2)))
    preds = (o>=0.5).astype(int).flatten()
    print(act, "MLP XOR preds:", preds)
