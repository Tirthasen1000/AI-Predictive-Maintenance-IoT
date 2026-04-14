def feature_engineering(df):
    print("⚙️ Feature engineering...")

    df['temp_vibration_ratio'] = df['temperature'] / (df['vibration'] + 1)

    return df