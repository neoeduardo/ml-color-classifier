import csv

import numpy as np
from sklearn.neural_network import MLPClassifier

with open("colors.csv") as f:
    rows = list(csv.DictReader(f))

X = np.array([[float(row["r"]), float(row["g"]), float(row["b"])] for row in rows])
X = X / X.sum(axis=1, keepdims=True)
y = np.array([row["color"] for row in rows])

X_train, y_train = X[:-20], y[:-20]
X_test, y_test = X[-20:], y[-20:]

model = MLPClassifier(hidden_layer_sizes=(8,), activation="relu",
                      solver="lbfgs", max_iter=5000, alpha=0.1, random_state=0)
model.fit(X_train, y_train)

print(f"Training accuracy: {model.score(X_train, y_train):.0%}")
print(f"Test accuracy:     {model.score(X_test, y_test):.0%}\n")

for actual, probs in zip(y_test[::5], model.predict_proba(X_test[::5])):
    i = probs.argmax()
    print(f"actual: {actual:6} predicted: {model.classes_[i]:6} confidence: {probs[i]:.0%}")