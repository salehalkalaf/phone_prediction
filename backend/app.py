from flask import Flask, request, jsonify
import pandas as pd
import joblib

app = Flask(__name__)

# Load the XGB model from .pkl
xgb_model = joblib.load("xgb_model.pkl")

@app.route("/")
def home():
    return "Flask backend is running! Use POST /predict to get predictions."

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    df = pd.DataFrame([data])
    prediction = xgb_model.predict(df)
    return jsonify({"prediction": prediction.tolist()})

if __name__ == "__main__":
    app.run(debug=True)
