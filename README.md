# ❤️ Heart Disease Prediction System (ANN + Flask)

A Machine Learning web application that predicts the **risk of heart disease** using patient health parameters.
The model is built using an **Artificial Neural Network (ANN)** and deployed as a **Flask web application**.

The application allows users to input health indicators such as cholesterol, blood pressure, BMI, and smoking status, and predicts the **probability of heart disease risk**.

---

# 🌐 Live Demo

🚀 **Live Application:**
PASTE_YOUR_RENDER_LINK_HERE

https://ann-heartrisk-predictor.onrender.com/

---

# 📊 Features

* Predicts **heart disease risk using ANN**
* Accepts **11 health parameters**
* Shows **risk percentage**
* Interactive **risk meter visualization**
* Clean and simple **web interface**
* Fully deployed online

---

# 🧠 Machine Learning Model

Algorithm used:

* Artificial Neural Network (ANN)
* Implemented using **scikit-learn MLPClassifier**

### Model Pipeline

1. Load dataset
2. Split dataset into training and testing sets
3. Standardize features using **StandardScaler**
4. Train ANN model
5. Save model using **pickle**
6. Deploy with **Flask**

---

# 📁 Project Structure

```
heart-disease-ann
│
├── app.py
├── train_model.py
├── heart_model.pkl
├── scaler.pkl
├── heart_disease.csv
├── requirements.txt
│
├── templates
│     └── index.html
│
└── static
      └── style.css
```

---

# 📥 Input Features

The model takes the following health indicators:

| Feature             | Description              |
| ------------------- | ------------------------ |
| age                 | Age of patient           |
| sex                 | 1 = Male, 0 = Female     |
| resting_bp          | Resting blood pressure   |
| cholesterol         | Total cholesterol        |
| triglycerides       | Triglyceride level       |
| hdl                 | High-density lipoprotein |
| ldl                 | Low-density lipoprotein  |
| fasting_blood_sugar | Diabetes indicator       |
| max_heart_rate      | Maximum heart rate       |
| bmi                 | Body Mass Index          |
| smoking             | Smoking status           |

---

# ⚙️ Installation (Run Locally)

Clone the repository:

```
git clone https://github.com/YOUR_USERNAME/heart-disease-ann.git
```

Go to project folder:

```
cd heart-disease-ann
```

Install dependencies:

```
pip install -r requirements.txt
```

Run the application:

```
python app.py
```

Open in browser:

```
http://127.0.0.1:5000
```

---

# 🚀 Deployment

The application is deployed using:

* **GitHub** for version control
* **Render** for cloud hosting

Deployment steps:

1. Push project to GitHub
2. Connect repository to Render
3. Install dependencies from `requirements.txt`
4. Run server using `gunicorn app:app`

---

# 🧪 Sample Input

Example test values:

```
Age: 55
Sex: 1
Resting BP: 140
Cholesterol: 230
Triglycerides: 180
HDL: 40
LDL: 150
Fasting Blood Sugar: 1
Max Heart Rate: 150
BMI: 28
Smoking: 1
```

Output:

```
High Risk of Heart Disease
Risk Score: 78%
```

---

# 🛠 Technologies Used

* Python
* Flask
* Scikit-learn
* Pandas
* HTML
* CSS
* Gunicorn
* Render

---

# 🎯 Future Improvements

* Larger medical dataset
* Deep learning model (TensorFlow / PyTorch)
* Doctor dashboard
* Risk factor visualization
* Patient history tracking

---

# 👩‍💻 Author

Priyanka J L

---

# ⭐ If you like this project

Give the repository a **star on GitHub** ⭐
