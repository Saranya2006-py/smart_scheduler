import numpy as np
from sklearn.tree import DecisionTreeClassifier

model = DecisionTreeClassifier()

X = np.array([
    [5, 20],
    [10, 5],
    [3, 15]
])

y = np.array([0, 1, 2])

model.fit(X, y)

def predict_best(processes):
    n = len(processes)
    avg_bt = sum(p["burst_time"] for p in processes) / n
    prediction = model.predict([[n, avg_bt]])
    return prediction[0]