import pandas as pd


def time_based_train_test_split(
    df: pd.DataFrame, date_col: str = "Date", test_ratio: float = 0.2
):
    """Zaman serisi verisini zaman sızıntısı (data leakage) olmadan böler."""
    df_sorted = df.sort_values(by=date_col).reset_index(drop=True)
    split_idx = int(len(df_sorted) * (1 - test_ratio))

    train = df_sorted.iloc[:split_idx]
    test = df_sorted.iloc[split_idx:]
    return train, test