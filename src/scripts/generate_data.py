import pandas as pd
import numpy as np
import os

np.random.seed(42)

# Ensure data folder exists
os.makedirs("data", exist_ok=True)

data = []

for _ in range(1000):

    # Simulated sensor values
    temperature = np.random.normal(70, 10)      # avg 70°C
    vibration = np.random.normal(0.05, 0.02)    # vibration level
    pressure = np.random.normal(40, 10)         # pressure
    rpm = np.random.normal(1400, 300)           # rotation speed
    humidity = np.random.normal(50, 15)         # environment

    # Clip values to realistic ranges
    temperature = np.clip(temperature, 40, 120)
    vibration = np.clip(vibration, 0.01, 0.15)
    pressure = np.clip(pressure, 10, 80)
    rpm = np.clip(rpm, 800, 2500)
    humidity = np.clip(humidity, 10, 100)

    # 🔥 Improved failure logic (MULTIPLE CONDITIONS)
    failure = 0

    if temperature > 85:
        failure = 1
    elif vibration > 0.08:
        failure = 1
    elif pressure > 65:
        failure = 1
    elif rpm > 2000:
        failure = 1
    elif (temperature > 75 and vibration > 0.07):
        failure = 1

    data.append([
        temperature,
        vibration,
        pressure,
        rpm,
        humidity,
        failure
    ])

# Create DataFrame
df = pd.DataFrame(data, columns=[
    "temperature",
    "vibration",
    "pressure",
    "rpm",
    "humidity",
    "failure"
])

# Save dataset
df.to_csv("data/sensor_data.csv", index=False)

print("✅ Improved dataset generated at data/sensor_data.csv")

# Show distribution
print("\n📊 Class Distribution:")
print(df["failure"].value_counts())