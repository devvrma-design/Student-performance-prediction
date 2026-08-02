from flask import Flask, render_template, request
import pickle
import pandas as pd

app = Flask(__name__)

# Load trained model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

print(model)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    try:
        # Get input values
        studytime = float(request.form["studytime"])
        failures = float(request.form["failures"])
        absences = float(request.form["absences"])

        # Create DataFrame with feature names
        input_data = pd.DataFrame({
            "studytime": [studytime],
            "failures": [failures],
            "absences": [absences]
        })

        # Predict
        prediction = model.predict(input_data)

        return render_template(
            "index.html",
            prediction_text=f"Predicted Final Marks: {prediction[0]:.2f}"
        )

    except Exception as e:
        return render_template(
            "index.html",
            prediction_text=f"Error: {str(e)}"
        )


if __name__ == "__main__":
    app.run(debug=True)