# modules/analysis.py
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
OUT_DIR  = os.path.join(DATA_DIR, "analysis_out")
os.makedirs(OUT_DIR, exist_ok=True)

AIR_PATH = os.path.join(DATA_DIR, "air_quality_clean.csv")

def load_air_data():
    if not os.path.exists(AIR_PATH):
        raise FileNotFoundError("Файл air_quality_clean.csv не найден.")
    df = pd.read_csv(AIR_PATH)
    if "datetime" in df.columns:
        df["datetime"] = pd.to_datetime(df["datetime"], errors="coerce")
        df["date"] = df["datetime"].dt.date
    return df

def eda_statistics(df):
    stats = df.describe().transpose()
    stats.to_csv(os.path.join(OUT_DIR, "basic_stats.csv"))
    print("✅ Базовая статистика сохранена: analysis_out/basic_stats.csv")
    return stats

def plot_hist(df):
    plt.figure(figsize=(8,5))
    df[["pm2_5","pm10","nitrogen_dioxide","ozone","carbon_monoxide"]].hist(bins=30, figsize=(12,8))
    plt.suptitle("Distribution of Air Pollutants")
    plt.savefig(os.path.join(OUT_DIR, "histograms.png"))
    plt.close()
    print("📊 Гистограммы сохранены.")

def plot_boxplot(df):
    plt.figure(figsize=(8,5))
    sns.boxplot(data=df[["pm2_5","pm10","nitrogen_dioxide","ozone","carbon_monoxide"]])
    plt.title("Boxplot of Pollutants")
    plt.savefig(os.path.join(OUT_DIR, "boxplot.png"))
    plt.close()
    print("📊 Boxplot сохранён.")

def plot_timeseries(df):
    plt.figure(figsize=(10,6))
    for col in ["pm2_5","pm10","nitrogen_dioxide","ozone","carbon_monoxide"]:
        if col in df.columns:
            plt.plot(df["datetime"], df[col], label=col)
    plt.legend()
    plt.title("Time Series of Pollutants")
    plt.savefig(os.path.join(OUT_DIR, "timeseries.png"))
    plt.close()
    print("📊 Линейный график сохранён.")

def plot_corr(df):
    plt.figure(figsize=(8,6))
    corr = df[["pm2_5","pm10","nitrogen_dioxide","ozone","carbon_monoxide"]].corr()
    sns.heatmap(corr, annot=True, cmap="coolwarm")
    plt.title("Correlation between Pollutants")
    plt.savefig(os.path.join(OUT_DIR, "heatmap.png"))
    plt.close()
    corr.to_csv(os.path.join(OUT_DIR, "correlations.csv"))
    print("📊 Тепловая карта и корреляции сохранены.")

def run_analysis():
    print("🚀 Запуск анализа AirQualityProjects\n")
    df = load_air_data()
    print(f"🔹 Загружено {len(df)} строк")

    # EDA
    eda_statistics(df)
    plot_hist(df)
    plot_boxplot(df)
    plot_timeseries(df)
    plot_corr(df)

    print("\n✅ Анализ завершён. Результаты в папке data/analysis_out")

if __name__ == "__main__":
    run_analysis()
