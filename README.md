# 🌍 SeismoPy

**A test-driven, leakage-safe machine learning pipeline for Turkish seismic catalog data.**

[![CI](https://github.com/keremsert54/SeismoPy/actions/workflows/tests.yml/badge.svg)](https://github.com/keremsert54/SeismoPy/actions)
![Python](https://img.shields.io/badge/python-3.11-blue.svg)
![Coverage](https://img.shields.io/badge/coverage-100%25-brightgreen.svg)
![License](https://img.shields.io/badge/license-MIT-orange.svg)

🇬🇧 **English** | [🇹🇷 Türkçe](README.tr.md)

> **⚠️ Scope note**
> Predicting the time or location of earthquakes is an unsolved problem in seismology. **SeismoPy is not an earthquake prediction or early warning system.**
> It is an open-source research library for processing, analyzing and modeling seismic catalog data with machine learning and explainable AI, built with a strong emphasis on methodological correctness and testing.

---

## Why this project exists

Earthquake catalogs are messy: irregular records, missing values, inconsistent coordinates. On top of that, many ML workflows split time-ordered events randomly, which lets the model "see the future" during training. This silent **data leakage** produces results that look good but mean nothing.

SeismoPy takes the opposite approach. Every step, from data ingestion to model evaluation, is built so that a model is only ever evaluated on events that happened **after** the data it was trained on, and the test suite verifies this.

## Pipeline overview

```mermaid
flowchart LR
    A[AFAD REST API] --> B[Ingestion<br/>data/raw]
    B --> C[Cleaning &<br/>validation]
    C --> D[Feature engineering<br/>data/processed]
    D --> E[Time-based<br/>train/test split]
    E --> F[Regression models<br/>Ridge · RF · GB]
    F --> G[Evaluation<br/>MSE · RMSE · R²]
    F --> H[SHAP<br/>explainability]
    C --> I[Statistical analysis<br/>Gutenberg-Richter · Omori]
```

## Key design decisions

| Decision | Why it matters |
|---|---|
| **Time-based split** instead of random split | Prevents forward-looking data leakage; the model is evaluated only on future events |
| **Automated leakage and edge-case tests** (`test_models.py`, `test_edge_cases.py`) | The split logic and failure modes (invalid coordinates, empty data, corrupted timestamps) are verified, not assumed |
| **Raw → processed data lineage** | Every transformation is traceable from the original AFAD response to the model input |
| **SHAP explainability** | Feature contributions can be inspected instead of treating the model as a black box |
| **Classical statistical seismology alongside ML** | Gutenberg-Richter b-value and Omori aftershock decay put the ML results in a domain context |

## Features

**Tested library (`src/`)**

1. **Data cleaning:** filters invalid dates, invalid coordinates and magnitudes, and handles empty or fully invalid input.
2. **Feature engineering:** time-windowed moving averages (including the single-row edge case).
3. **Time-based split and regression models:** leakage-checked split and models whose predictions are range-checked.
4. **Quality assurance:** unit, integration and edge-case tests with Pytest, **100% line coverage of `src/`** verified with `pytest-cov` and run on every push through GitHub Actions.

**Analysis workflow**

- Data collection from the official AFAD REST API (`deprem.afad.gov.tr/apiv2/event/filter`) with raw → processed data lineage
- Exploratory analysis of magnitude over time with 7-day and 30-day rolling averages
- Regression models: Linear Regression, Ridge, Random Forest and Gradient Boosting, evaluated with MSE, RMSE and R²
- SHAP-based feature importance analysis
- Gutenberg-Richter b-value estimation per spatial cluster
- Omori-law aftershock decay analysis (in progress)

## Data

| Item | Details |
|---|---|
| Source | AFAD earthquake catalog (official REST API) |
| Raw file | `data/raw/afad_deprem_raw.csv` |
| Processed file | `data/processed/afad_deprem_clean.csv` |
| Size and period | about 214,000 events, August 2021 – July 2026 |
| Key columns | `EventID`, `Date` (M/D/YYYY h:mm:ss AM/PM), `Latitude`, `Longitude`, `Depth`, `Magnitude`, `Type`, `Rms`, `Location`, `Province`, `District`, `Neighborhood` |
| Derived modeling features | `Year`, `Month`, `Day`, `Hour`, `City_Freq` (province frequency, computed on the training set only), rolling averages |

## Results

**Model comparison**

Chronological 80/20 split: models are trained on 171,534 events (Aug 2021 – Sep 2025) and evaluated on the 42,884 later events (Sep 2025 – Jul 2026). Default hyperparameters, no tuning. Reproduce with `python scripts/evaluate_models.py`.

| Model | MSE | RMSE | R² |
|---|---|---|---|
| Baseline (training mean) | 0.3690 | 0.6074 | -0.0962 |
| Linear Regression | 0.3335 | 0.5775 | 0.0092 |
| Ridge | 0.3335 | 0.5775 | 0.0092 |
| Random Forest | 0.2840 | 0.5330 | 0.1561 |
| **Gradient Boosting** | **0.2814** | **0.5305** | **0.1640** |

*Ablation: without calendar features (Year, Month, Day, Hour)*

| Model | MSE | RMSE | R² |
|---|---|---|---|
| Baseline (training mean) | 0.3690 | 0.6074 | -0.0962 |
| Linear Regression | 0.3399 | 0.5830 | -0.0099 |
| Ridge | 0.3399 | 0.5830 | -0.0099 |
| Random Forest | 0.3182 | 0.5641 | 0.0546 |
| Gradient Boosting | 0.2885 | 0.5371 | 0.1430 |

**How to read these results**

- Gradient Boosting performs best and lowers RMSE by about 13% compared with the baseline. The explained variance is modest (R² ≈ 0.16), which is expected: the magnitude of a single event is not determined by its location, depth and timing. This is consistent with the scope note above.
- The baseline R² is negative because the mean magnitude of the test period differs from that of the training period (the rolling-average plot below shows a declining trend). A random split would hide this distribution shift, which is exactly why the split is time-based.
- Removing calendar features lowers performance, especially for Random Forest (R² 0.156 → 0.055). These features likely capture temporal drift in the catalog rather than a physical relationship, so they should be interpreted with caution.

**Exploratory analysis: magnitude over time**

Daily mean magnitude with 7-day and 30-day rolling averages. The sharp peaks correspond to aftershock-heavy periods (for example, the early 2023 peak follows the February 2023 Kahramanmaraş earthquakes).

![Daily mean magnitude with rolling averages](reports/figures/magnitude_rolling_average.png)

**Model explainability (SHAP, Random Forest)**

SHAP summary plot showing how each feature pushes the model's magnitude estimate up or down. SHAP describes what the model relies on, not a physical or causal relationship.

![SHAP summary plot](reports/figures/shap_summary_rf.png)

**Gutenberg-Richter b-value by spatial cluster** (Mc = 2.5)

b-values estimated per spatial cluster, compared with the global tectonic average of b ≈ 1.0.

![Gutenberg-Richter b-value by cluster](reports/figures/gutenberg_richter_by_cluster.png)

## Project structure

```text
SeismoPy/
├── .github/workflows/
│   └── tests.yml                    # GitHub Actions CI pipeline
├── data/
│   ├── raw/                         # Raw AFAD seismic records
│   └── processed/                   # Cleaned, feature-engineered data
├── notebooks/                       # EDA, Gutenberg-Richter & Omori analysis
├── reports/figures/                 # EDA, time-series, SHAP & performance plots
├── src/
│   ├── data_processing.py           # Ingestion, cleaning & filtering
│   ├── feature_engineering.py       # Rolling and time-series features
│   └── models.py                    # Time-based split, ML models & SHAP
├── tests/
│   ├── conftest.py                  # Fixtures & mock datasets
│   ├── test_data_processing.py      # Cleaning tests
│   ├── test_feature_engineering.py  # Feature calculation tests
│   ├── test_models.py               # Time-based split & leakage tests
│   └── test_edge_cases.py           # Invalid coordinates, empty data, pipeline
├── scripts/
│   └── evaluate_models.py           # Reproduces the model comparison table
├── pytest.ini
├── requirements.txt
├── README.md
└── README.tr.md                     # Detailed Turkish documentation
```

## Getting started

```bash
# 1. Clone the repository
git clone https://github.com/keremsert54/SeismoPy.git
cd SeismoPy

# 2. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS / Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the test suite
pytest
```

## Testing

```bash
pytest                          # run all tests
pytest -v -s --cov=src          # verbose output with coverage report (9 tests, 100% line coverage of src/)
```

## Limitations and future work

- The task is magnitude regression from catalog-derived features. Explained variance is modest (R² ≈ 0.16 for the best model), so this is a modeling exercise on historical data, not a forecasting tool.
- Models use default hyperparameters. Calendar features (Year, Month, Day, Hour) improve scores but probably reflect catalog drift rather than physics.
- Results depend on a single catalog (AFAD). Catalog completeness and magnitude type can vary over time, which affects statistics such as the Gutenberg-Richter b-value.
- Planned: stronger baselines, time-series cross-validation, hyperparameter tuning, and additional catalogs (e.g. Kandilli).

## Tech stack

Python 3.11 · Pandas · NumPy · SciPy · scikit-learn · SHAP · Matplotlib · Seaborn · Pytest · pytest-cov · GitHub Actions · Jupyter

## How to cite

```bibtex
@software{sert2026seismopy,
  author = {Sert, Kerem},
  title  = {SeismoPy: A Test-Driven Machine Learning Pipeline for Turkish Seismic Data},
  year   = {2026},
  url    = {https://github.com/keremsert54/SeismoPy}
}
```

## Author

**Kerem Sert**, Information Systems Engineering student at Piri Reis University
🌐 [keremsert.com.tr](https://keremsert.com.tr) · 💼 [LinkedIn](https://linkedin.com/in/keremsert) · 💻 [GitHub](https://github.com/keremsert54)

## License

MIT License © 2026 Kerem Sert
