import joblib

def predict(X):
    print("🔮 Making predictions...")

    model = joblib.load("models/model.pkl")
    predictions = model.predict(X)

    return predictions