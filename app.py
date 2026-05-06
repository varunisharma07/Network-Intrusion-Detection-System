from flask import Flask, request
import joblib
import numpy as np

app = Flask(__name__)

# Line 7: Fixed "modcl" typo to "model"
model = joblib.load("nids_model.pkl")

@app.route('/')
def home():
    return "NIDS Backend Running"

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    # Line 16: Ensuring all features are included as per your updated logic
    features = np.array([[data['duration'], data['protocol'], data['service']]])
    prediction = model.predict(features)
    return {"result": int(prediction[0])}

# Line 20: CRITICAL FIX - Removed extra spaces from " __main__ "
if __name__ == "__main__" :
    print("Starting Flask server...")
    app.run(debug=True)