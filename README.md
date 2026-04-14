# ⚙️ AI-Powered Predictive Maintenance System for IoT Devices

---

## 📌 Project Overview

This project is an **AI-based predictive maintenance system** that analyzes IoT sensor data to predict machine failures before they occur.

It simulates real-world industrial systems used in manufacturing plants, power systems, and automated production environments.

---

## 🎯 Problem Statement

Unexpected machine failures can lead to:

* Production downtime ⏳
* High maintenance costs 💰
* Safety risks ⚠️

This project helps prevent failures by predicting them in advance using machine learning.

---

## 💼 Industry Relevance

This system reflects real-world applications used in:

* Manufacturing plants 🏭 → machine monitoring
* Power plants ⚡ → turbine health prediction
* Automotive industry 🚗 → engine diagnostics
* Aviation ✈️ → predictive maintenance

---

## 🧠 Key Concepts Used

* Machine Learning (Classification)
* Sensor Data Analysis
* Predictive Maintenance
* Feature Engineering
* Alert Generation

---

## 🧰 Tech Stack

* Python 🐍
* Pandas
* NumPy
* Scikit-learn
* Matplotlib

---

## 📊 Project Architecture

```
Sensor Data → Preprocessing → Feature Engineering → ML Model → Failure Prediction → Alerts → Visualization
```

---

## 📁 Folder Structure

```
AI-Predictive-Maintenance-IoT/
│
├── data/
│   └── sensor_data.csv
│
├── images/
│   ├── class distribution.jpeg
│   ├── confusion_matrix.png
│   ├── confution matrix.png
│   ├── dataset preview .jpeg
│   ├── feature importance.png
│   ├── feature_importance.png
│   ├── folder structure.jpeg
│   ├── generating dataset.jpeg
│   ├── prediction.png
│   └── training log.jpeg
│
├── models/
│
├── src/
│   ├── scripts/
│   │   └── generate_data.py
│   │
│   ├── data_loader.py
│   ├── preprocess.py
│   ├── features.py
│   ├── model.py
│   ├── predict.py
│   └── visualize.py
│
├── main.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

---

## ▶️ How to Run

```bash
python main.py
```

---

## 🧪 Workflow

1. Load IoT sensor dataset
2. Clean and preprocess data
3. Perform feature engineering
4. Train machine learning model
5. Predict machine failure
6. Generate alerts
7. Visualize results

---

## ⚠️ Failure Detection Logic

* `0` → Machine is healthy
* `1` → Machine failure predicted

---

## 📊 Results

* Predicts machine failures accurately
* Identifies important features
* Generates alerts
* Visualizes system performance

---

## 📸 Screenshots

### 📊 Dataset Preview

![Dataset](images/dataset preview .jpeg)

### 📊 Class Distribution

![Distribution](images/class distribution.jpeg)

### 📈 Feature Importance

![Features](images/feature_importance.png)

### 📊 Confusion Matrix

![Confusion](images/confusion_matrix.png)

### 📉 Prediction Output

![Prediction](images/prediction.png)

### 🧾 Training Log

![Training](images/training log.jpeg)

### 📁 Folder Structure

![Structure](images/folder structure.jpeg)

### ⚙️ Data Generation

![Generation](images/generating dataset.jpeg)

---

## 📊 Evaluation Metrics

* Accuracy
* Precision
* Recall
* F1 Score

---

## 🧠 Learning Outcomes

* IoT data analysis
* Predictive maintenance systems
* Feature engineering
* Machine learning workflows
* Visualization techniques

---

## 🚀 Future Improvements

* Real-time IoT streaming
* Time-series models (LSTM)
* Streamlit dashboard
* Edge AI deployment

---

## 💼 Conclusion

This project demonstrates how AI can predict machine failures using sensor data, helping industries reduce downtime and improve efficiency.

---

## 👨‍💻 Author

* Tirtha Sen

---

## ⭐ If you found this project useful, consider giving it a star!
