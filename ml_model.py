import numpy as np
from sklearn.linear_model import LinearRegression

# dummy training data (prototype simulation)
X = np.array([
    [300, 2, 28, 7],
    [600, 6, 35, 8.5],
    [800, 10, 42, 9],
    [150, 1, 25, 7]
])

y = np.array([10, 60, 90, 5])  # risk %

model = LinearRegression()
model.fit(X, y)

def predict_risk(data):
    features = np.array([[data.tds, data.turbidity, data.temperature, data.ph]])
    prediction = model.predict(features)[0]
    return max(0, min(round(prediction, 2), 100))