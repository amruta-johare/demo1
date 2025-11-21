import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
data = {
    'age': [25, 45, 52, 36, 60, 23],
    'bp': [120, 140, 160, 135, 180, 110],
    'chol': [200, 240, 260, 220, 300, 190],
    'disease': [0, 1, 1, 0, 1, 0]
}

df = pd.DataFrame(data)
#Replace with exam dataset: churn, telecom, marks, diabetes, anything.
X = df.drop('disease', axis=1)
y = df['disease']
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=1
)

from sklearn.linear_model import LogisticRegression

model = LogisticRegression()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

acc = accuracy_score(y_test, y_pred)
print("Accuracy:", acc)

print("Predictions:")
print(y_pred)
