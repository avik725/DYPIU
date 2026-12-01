import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, accuracy_score, classification_report
import matplotlib.pyplot as plt

#Create Dataset
X = np.array([[1],[2],[3],[4],[5],[6],[7],[8],[9],[10]])
y_continous = np.array([35, 40, 45, 52, 55, 63, 68, 74, 82, 88])

#Convert Marks into Binary Classes
# 1 if marks >= 60, otherwise 0
y = (y_continous>=60).astype(int)
print("Class Labels: ",y)

# Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train Model
model = LogisticRegression()
model.fit(X_train, y_train)

# Predict and Evaluate Model
y_pred = model.predict(X_test)
print("Accurace Score: ", accuracy_score(y_test, y_pred))
print("Confusion Matrix: ", confusion_matrix(y_test, y_pred))
print("Classification Report: ", classification_report(y_test, y_pred, zero_division=0))

# Visualize Logistic Regression Result
X_sorted = np.sort(X, axis=0)
y_prob = model.predict_proba(X_sorted)[:, 1]

plt.scatter(X, y, color='red', label="Actual Classes")
plt.plot(X_sorted, y_prob, color="blue", label="Logistic Regression Curve")
plt.axhline(0.5, color='gray', linestyle='--', label="Decision Threshold (0.5)")
plt.xlabel("Study Hours")
plt.ylabel("Probability of Passing")
plt.legend()
plt.grid()
plt.show()