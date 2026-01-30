import pandas as pd   # ← THIS WAS MISSING

def preprocess_data(df, date_col, city_col, selected_city):
    df[date_col] = pd.to_datetime(df[date_col], errors='coerce')
    df = df.dropna(subset=[date_col])
    filtered_df = df[df[city_col] == selected_city]
    filtered_df = filtered_df.sort_values(by=date_col)
    return filtered_df
