from src.data_loader import load_data
from src.preprocess import clean_data
from src.features import feature_engineering
from src.model import train_model
from src.predict import predict
from src.visualize import plot_predictions

from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

import os

# -----------------------------------
# Step 0: Generate Dataset Automatically
# -----------------------------------
print("📡 Generating dataset...")

os.system("python src/scripts/generate_data.py")

# -----------------------------------
# Step 1: Load Data
# -----------------------------------
df = load_data("data/sensor_data.csv")

# -----------------------------------
# Step 2: Clean Data
# -----------------------------------
df = clean_data(df)

# -----------------------------------
# Step 3: Feature Engineering
# -----------------------------------
df = feature_engineering(df)

# -----------------------------------
# Step 4: Split Features & Target
# -----------------------------------
X = df.drop("failure", axis=1)
y = df["failure"]

# 🔍 Check class distribution
print("\n📊 Class Distribution:")
print(y.value_counts())

# -----------------------------------
# Step 5: Train-Test Split (IMPORTANT)
# -----------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y   # 🔥 ensures balanced split
)

# -----------------------------------
# Step 6: Train Model
# -----------------------------------
model = train_model(X_train, y_train)

# -----------------------------------
# Step 7: Predict
# -----------------------------------
y_pred = predict(X_test)

# 🔍 Debug predictions
print("\n🔍 Sample Predictions:")
print(y_pred[:20])

# -----------------------------------
# Step 8: Evaluate
# -----------------------------------
print("\n📈 Model Performance:")
print("Accuracy:", accuracy_score(y_test, y_pred))

print("\n📊 Classification Report:")
print(classification_report(y_test, y_pred))

# -----------------------------------
# Step 9: Visualization
# -----------------------------------
plot_predictions(y_test.values, y_pred)