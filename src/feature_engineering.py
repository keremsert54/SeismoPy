import pandas as pd


def add_moving_averages(
    df: pd.DataFrame, target_col: str = "Magnitude", windows: list = [7, 30]
) -> pd.DataFrame:
    """Belirtilen pencere boyutlarına göre hareketli ortalamaları ekler."""
    df_feat = df.copy()
    for w in windows:
        df_feat[f"MA{w}_{target_col}"] = (
            df_feat[target_col].rolling(window=w, min_periods=1).mean()
        )
    return df_feat