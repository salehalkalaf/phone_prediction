from flask import Flask, request, jsonify

app = Flask(__name__)

# Example route
@app.route("/")
def home():
    return "Flask backend is running!"

# Example ML prediction route
@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()  # get JSON data from frontend
    # Fake prediction (replace with your ML model)
    prediction = {"price_range": 2}  
    return jsonify(prediction)

if __name__ == "__main__":
    app.run(debug=True)
