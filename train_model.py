import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import pickle

# Load dataset
data = pd.read_csv("student_data.csv")

# Select required columns
data = data[["studytime", "failures", "absences", "G3"]]

X = data[["studytime", "failures", "absences"]]
y = data["G3"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

accuracy = model.score(X_test, y_test)

print("Model trained successfully!")
print("Accuracy:", round(accuracy * 100, 2), "%")