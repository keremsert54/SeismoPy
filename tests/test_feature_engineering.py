import pandas as pd
import pytest
from src.feature_engineering import add_moving_averages


def test_moving_averages_calculation(sample_clean_time_series_data):
    df_feat = add_moving_averages(
        sample_clean_time_series_data, windows=[7, 30]
    )

    assert "MA7_Magnitude" in df_feat.columns
    assert "MA30_Magnitude" in df_feat.columns
    assert not df_feat["MA7_Magnitude"].isna().any()

    # İlk elemanın hareketli ortalaması kendisine eşit olmalı (min_periods=1)
    assert (
        df_feat["MA7_Magnitude"].iloc[0]
        == sample_clean_time_series_data["Magnitude"].iloc[0]
    )