def create_train_test_split(df, time_col: str = "timestamp", split_ratio: float = 0.8):
    df_sorted = df.sort_values(time_col)
    cutoff = int(len(df_sorted) * split_ratio)
    return df_sorted.iloc[:cutoff], df_sorted.iloc[cutoff:]
