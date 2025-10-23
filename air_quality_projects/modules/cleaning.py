import pandas as pd

def clean_air_data(df_air):
    """
    Очищает данные о качестве воздуха из Open-Meteo.
    """
    if df_air.empty:
        print("⚠️ DataFrame пустой — нечего чистить")
        return df_air

    # Удаляем дубликаты
    df_air = df_air.drop_duplicates()
    
    # Open-Meteo возвращает колонку 'time' - переименовываем для удобства
    if "time" in df_air.columns:
        df_air["datetime"] = pd.to_datetime(df_air["time"], errors="coerce")
        df_air = df_air.drop(columns=["time"])
    
    # Удаляем строки где все значения загрязнений NaN
    pollution_cols = ["pm10", "pm2_5", "carbon_monoxide", "nitrogen_dioxide", "ozone"]
    existing_cols = [col for col in pollution_cols if col in df_air.columns]
    
    if existing_cols:
        df_air = df_air.dropna(subset=existing_cols, how="all")
    
    # Сортируем по дате
    if "datetime" in df_air.columns:
        df_air = df_air.sort_values("datetime").reset_index(drop=True)
    
    print(f"✅ Очищено строк воздуха: {len(df_air)}")
    return df_air


def clean_disease_data(df_diseases):
    """
    Очищает данные о болезнях из Wikipedia.
    """
    if df_diseases.empty:
        print("⚠️ DataFrame пустой — нечего чистить")
        return df_diseases

    # Удаляем полностью пустые строки
    df_diseases = df_diseases.dropna(how="all")
    
    # Удаляем дубликаты
    df_diseases = df_diseases.drop_duplicates()
    
    # Сбрасываем индекс
    df_diseases = df_diseases.reset_index(drop=True)
    
    print(f"✅ Очищено строк болезней: {len(df_diseases)}")
    return df_diseases