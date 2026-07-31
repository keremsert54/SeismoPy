import pandas as pd


def clean_earthquake_data(df: pd.DataFrame) -> pd.DataFrame:
    """Deprem veri setini temizler ve geçerli aralıklara göre filtreler."""
    df_clean = df.copy()

    # Tarih dönüşümü
    df_clean["Date"] = pd.to_datetime(
        df_clean["Date"], format="mixed", errors="coerce"
    )

    # NaN tarih ve büyüklükleri temizle
    df_clean = df_clean.dropna(subset=["Date", "Magnitude"])

    # Geçerli büyüklük (0-10 arası)
    df_clean = df_clean[
        (df_clean["Magnitude"] > 0) & (df_clean["Magnitude"] <= 10)
    ]

    # Koordinat kontrolleri
    if "Latitude" in df_clean.columns:
        df_clean = df_clean[
            (df_clean["Latitude"] >= -90) & (df_clean["Latitude"] <= 90)
        ]
    if "Longitude" in df_clean.columns:
        df_clean = df_clean[
            (df_clean["Longitude"] >= -180) & (df_clean["Longitude"] <= 180)
        ]

    return df_clean.reset_index(drop=True)