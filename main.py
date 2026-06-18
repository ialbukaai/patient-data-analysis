import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def generate_data():
    data = {
        "Zeit": pd.date_range(start="2024-01-01", periods=100, freq="h"),
        "Herzfrequenz": np.random.randint(60, 100, 100),
        "Sauerstoff": np.random.randint(88, 100, 100),
        "Temperatur": np.random.normal(37, 0.5, 100)
    }
    return pd.DataFrame(data)

def analyze_data(df):
    print("Statistik:")
    print(df.describe())

    df["Alarm_Sauerstoff"] = df["Sauerstoff"] < 92
    df["Alarm_Temperatur"] = df["Temperatur"] > 38

    alarms = df[df["Alarm_Sauerstoff"] | df["Alarm_Temperatur"]]
    print("\nAlarm-Fälle:")
    print(alarms)

def plot_data(df):
    plt.figure()
    plt.plot(df["Zeit"], df["Herzfrequenz"])
    plt.title("Herzfrequenz Verlauf")
    plt.xlabel("Zeit")
    plt.ylabel("BPM")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def main():
    df = generate_data()
    analyze_data(df)
    plot_data(df)

if __name__ == "__main__":
    main()