import numpy as np
import pandas as pd
import pytest
from sklearn.ensemble import RandomForestRegressor
from src.models import time_based_train_test_split


def test_time_based_split_no_data_leakage(sample_clean_time_series_data):
    train, test = time_based_train_test_split(
        sample_clean_time_series_data, test_ratio=0.2
    )

    max_train_date = train["Date"].max()
    min_test_date = test["Date"].min()

    assert max_train_date < min_test_date
    assert len(train) + len(test) == len(sample_clean_time_series_data)


def test_model_prediction_range(sample_clean_time_series_data):
    """Model tahminlerinin fiziksel sınırlar içinde (0-10 M) kaldığını doğrular."""
    df = sample_clean_time_series_data.copy()
    df["MA7"] = df["Magnitude"].rolling(7, min_periods=1).mean()

    X = df[["Depth", "event_count", "MA7"]]
    y = df["Magnitude"]

    model = RandomForestRegressor(n_estimators=10, random_state=42)
    model.fit(X, y)

    preds = model.predict(X)

    # Tahminlerin hiçbiri negatif olmamalı ve 10 M'den büyük olmamalı
    assert (preds >= 0).all()
    assert (preds <= 10).all()