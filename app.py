from flask import Flask, render_template, request, jsonify
import numpy as np
import joblib

app = Flask(__name__)

# Load ML Model
model = joblib.load("model/heart_model.pkl")

# ---------------- HOME PAGE ----------------
@app.route("/")
def home():
    return render_template("index.html")


# ---------------- ML PREDICTION API ----------------
@app.route("/predict", methods=["POST"])
def predict():

    data = request.json

    age = float(data["age"])
    bp = float(data["bp"])
    chol = float(data["chol"])
    bpm = float(data["bpm"])

    # ⚠ Example feature format
    features = np.array([[age,1,2,bp,chol,0,1,bpm,0,1,2,0,2]])

    prediction = model.predict(features)

    if prediction[0] == 1:
        result = "Heart Disease Detected"
    else:
        result = "No Heart Disease"

    return jsonify({"result": result})


if __name__ == "__main__":
    app.run(debug=True)
