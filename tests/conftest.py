import numpy as np
import pandas as pd
import pytest


@pytest.fixture
def sample_raw_earthquake_data():
    """Testler için bozuk/eksik değerler içeren sahte ham veri seti."""
    return pd.DataFrame({
        "Date": [
            "2023-02-06 04:17:00",
            "invalid_date",
            "2023-02-06 13:24:00",
            "2023-02-07 10:00:00",
            "2023-02-08 12:00:00",
        ],
        "Magnitude": [7.8, -1.0, 7.5, 4.5, np.nan],
        "Depth": [10.0, 5.0, 7.0, 15.0, 8.0],
        "Latitude": [37.17, 95.0, 38.07, 37.5, 36.9],  # 95.0 geçersiz enlem
        "Longitude": [37.08, 37.1, 37.2, 185.0, 37.0],  # 185.0 geçersiz boylam
        "Province": ["Kahramanmaraş", "Unknown", "Malatya", "Gaziantep", None],
    })


@pytest.fixture
def sample_clean_time_series_data():
    """Zaman serisi ve ML testleri için sıralı ve temiz günlük veri."""
    dates = pd.date_range(start="2023-01-01", periods=60, freq="D")
    np.random.seed(42)
    return pd.DataFrame({
        "Date": dates,
        "Magnitude": np.random.uniform(1.5, 5.0, size=60),
        "Depth": np.random.uniform(5.0, 30.0, size=60),
        "event_count": np.random.randint(1, 20, size=60),
    })