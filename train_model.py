import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier

print("Loading dataset...")

data = pd.read_csv("heart_disease.csv")

# Features
X = data.drop("heart_disease", axis=1)

# Target
y = data["heart_disease"]

print("Splitting dataset...")

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Scaling data...")

scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

print("Training ANN model...")

model = MLPClassifier(hidden_layer_sizes=(32,16), max_iter=1000)

model.fit(X_train, y_train)

accuracy = model.score(X_test, y_test)

print("Model Accuracy:", accuracy)

pickle.dump(model, open("heart_model.pkl","wb"))
pickle.dump(scaler, open("scaler.pkl","wb"))

print("Model saved successfully!")