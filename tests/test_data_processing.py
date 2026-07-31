import pandas as pd
import pytest
from src.data_processing import clean_earthquake_data


def test_clean_earthquake_data_filters_invalid_dates(
    sample_raw_earthquake_data,
):
    df_clean = clean_earthquake_data(sample_raw_earthquake_data)
    assert not df_clean["Date"].isna().any()
    assert len(df_clean) < len(sample_raw_earthquake_data)


def test_clean_earthquake_data_filters_invalid_coordinates_and_magnitudes(
    sample_raw_earthquake_data,
):
    df_clean = clean_earthquake_data(sample_raw_earthquake_data)

    assert (df_clean["Magnitude"] > 0).all()
    assert (df_clean["Latitude"].between(-90, 90)).all()
    assert (df_clean["Longitude"].between(-180, 180)).all()