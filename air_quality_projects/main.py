# main.py
import os
from modules.api_data import get_air_quality_data
from modules.cleaning import clean_air_data
from modules.utils import save_csv, save_json

def main():
    print("🚀 Запуск проекта AirQualityProjects\n")
    
    # Создаём папку data, если её нет
    os.makedirs("data", exist_ok=True)

    # 1. Данные воздуха из Open-Meteo (Алматы)
    print("📡 Загрузка данных о качестве воздуха (Open-Meteo API)...")
    try:
        df_air = get_air_quality_data(latitude=43.25, longitude=76.95, days=7)
        
        if not df_air.empty:
            # Сохраняем сырые данные
            save_csv(df_air, "data/air_quality_raw.csv")
            save_json(df_air, "data/air_quality_raw.json")

            # Очистка данных
            df_air_clean = clean_air_data(df_air)
            save_csv(df_air_clean, "data/air_quality_clean.csv")
            print(f"✅ Готово! {len(df_air_clean)} строк сохранено в data/air_quality_clean.csv")
        else:
            print("⚠️ Данные о воздухе не загружены")
    except Exception as e:
        print(f"❌ Ошибка при работе с API: {e}")

    print("\n✅ Процесс завершён!")

if __name__ == "__main__":
    main()
