import numpy as np
import pandas as pd
import pytest
from src.data_processing import clean_earthquake_data
from src.feature_engineering import add_moving_averages
from src.models import time_based_train_test_split


def test_clean_earthquake_data_empty_input():
    """Boş DataFrame girildiğinde kodun çökmeden boş DataFrame döndürdüğünü doğrular."""
    empty_df = pd.DataFrame(
        columns=["Date", "Magnitude", "Depth", "Latitude", "Longitude"]
    )
    result = clean_earthquake_data(empty_df)

    assert isinstance(result, pd.DataFrame)
    assert len(result) == 0


def test_clean_earthquake_data_all_invalid():
    """Tüm satırların bozuk/geçersiz olduğu durumda filtrelenip boş dönmesini doğrular."""
    invalid_df = pd.DataFrame({
        "Date": ["invalid_1", "invalid_2"],
        "Magnitude": [-5.0, 15.0],  # Geçersiz büyüklükler
        "Latitude": [100.0, -100.0],  # Geçersiz enlemler
        "Longitude": [200.0, -200.0],  # Geçersiz boylamlar
    })
    result = clean_earthquake_data(invalid_df)

    assert len(result) == 0


def test_moving_averages_single_row():
    """Pencere boyutundan az veri olduğunda (örneğin 1 satır) hata vermediğini doğrular."""
    single_row_df = pd.DataFrame({
        "Date": [pd.Timestamp("2023-02-06")],
        "Magnitude": [7.8],
    })
    result = add_moving_averages(
        single_row_df, target_col="Magnitude", windows=[7, 30]
    )

    assert len(result) == 1
    assert result["MA7_Magnitude"].iloc[0] == 7.8
    assert result["MA30_Magnitude"].iloc[0] == 7.8


def test_full_pipeline_integration(sample_raw_earthquake_data):
    """Veri temizleme, özellik mühendisliği ve train/test bölme akışının uçtan uca testi."""
    # 1. Temizle
    df_clean = clean_earthquake_data(sample_raw_earthquake_data)
    assert not df_clean.empty

    # 2. Özellik ekle
    df_feat = add_moving_averages(df_clean, windows=[7])
    assert "MA7_Magnitude" in df_feat.columns

    # 3. Böl
    train, test = time_based_train_test_split(df_feat, test_ratio=0.5)
    assert len(train) + len(test) == len(df_feat)