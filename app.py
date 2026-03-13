from flask import Flask, render_template, request
import pickle
import pandas as pd

app = Flask(__name__)

# Load trained model and scaler
model = pickle.load(open("heart_model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))


# Home Page
@app.route("/")
def home():
    return render_template("index.html", prediction_text="", risk=0)


# Prediction Route
@app.route("/predict", methods=["POST"])
def predict():

    try:
        age = float(request.form["age"])
        sex = float(request.form["sex"])
        resting_bp = float(request.form["resting_bp"])
        cholesterol = float(request.form["cholesterol"])
        triglycerides = float(request.form["triglycerides"])
        hdl = float(request.form["hdl"])
        ldl = float(request.form["ldl"])
        fasting_blood_sugar = float(request.form["fasting_blood_sugar"])
        max_heart_rate = float(request.form["max_heart_rate"])
        bmi = float(request.form["bmi"])
        smoking = float(request.form["smoking"])

    except:
        return render_template(
            "index.html",
            prediction_text="⚠ Please fill all fields correctly",
            risk=0
        )

    # Create dataframe with user input
    input_data = pd.DataFrame([{
        "age": age,
        "sex": sex,
        "resting_bp": resting_bp,
        "cholesterol": cholesterol,
        "triglycerides": triglycerides,
        "hdl": hdl,
        "ldl": ldl,
        "fasting_blood_sugar": fasting_blood_sugar,
        "max_heart_rate": max_heart_rate,
        "bmi": bmi,
        "smoking": smoking
    }])

    # Scale input
    input_scaled = scaler.transform(input_data)

    # Prediction
    prediction = model.predict(input_scaled)[0]
    probability = model.predict_proba(input_scaled)[0][1]

    risk = round(probability * 100, 2)

    if prediction == 1:
        result = f"⚠ High Risk of Heart Disease ({risk}%)"
    else:
        result = f"✅ Low Risk ({100 - risk}%)"

    return render_template(
        "index.html",
        prediction_text=result,
        risk=risk
    )


# Run server
if __name__ == "__main__":
    app.run(debug=True)