from sklearn.ensemble import RandomForestClassifier
import joblib
import os
import matplotlib.pyplot as plt

def train_model(X, y):
    print("🤖 Training model...")

    # Create model
    model = RandomForestClassifier(
        n_estimators=200,
        max_depth=10,
        class_weight="balanced",
        random_state=42
    )

    # Train model
    model.fit(X, y)

    # Save model
    os.makedirs("models", exist_ok=True)
    joblib.dump(model, "models/model.pkl")
    print("✅ Model saved at models/model.pkl")

    # -----------------------------------
    # 🔥 Feature Importance (NEW)
    # -----------------------------------
    print("📊 Generating feature importance...")

    importances = model.feature_importances_
    features = X.columns

    os.makedirs("images", exist_ok=True)

    plt.figure(figsize=(8, 5))
    plt.barh(features, importances)
    plt.xlabel("Importance")
    plt.title("Feature Importance")

    plt.savefig("images/feature_importance.png")
    plt.show()

    print("✅ Saved feature importance at images/feature_importance.png")

    return model