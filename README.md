# 🌍 SeismoPy: Seismic Data Processing & Machine Learning Pipeline (TDD)

[![CI / Pytest & Coverage](https://github.com/keremsert54/SeismoPy/actions/workflows/tests.yml/badge.svg)](https://github.com/keremsert54/SeismoPy/actions)
![Python Version](https://img.shields.io/badge/python-3.11-blue.svg)
![Coverage](https://img.shields.io/badge/coverage-100%25-brightgreen.svg)
![Pytest](https://img.shields.io/badge/pytest-9.1.1-green.svg)
![License](https://img.shields.io/badge/license-MIT-orange.svg)

[ 🇬🇧 English ](#english) | [ 🇹🇷 Türkçe ](#türkçe)

---

<a name="english"></a>
## 🇬🇧 English Description

> **⚠️ SCIENTIFIC DISCLAIMER & SCOPE NOTE**  
> Predicting the exact time or location of earthquakes remains an unsolved problem in seismology. **SeismoPy is NOT an earthquake prediction or early warning system.**  
> This project is an individually developed, open-source, test-driven research library designed for processing, analyzing, and modeling Turkish seismic data using Machine Learning and Explainable AI (XAI) principles.

### 🎯 Purpose & Core Architecture
In seismic data science, irregular telemetry, missing sensor inputs, and naive time-series splits often lead to severe **data leakage**. **SeismoPy** addresses these challenges by providing an automated data pipeline that ingests, cleans, enriches, and models seismic event logs from official sources (such as AFAD and Kandilli Observatory) under strict **Test-Driven Development (TDD)** principles.

### 📌 Project Scope & Core Modules
SeismoPy is an end-to-end seismic data pipeline and modular research library engineered to achieve **100% code coverage**:

1. **Environment & Dependency Management:** Integrated core scientific and QA libraries (`requests`, `pandas`, `numpy`, `matplotlib`, `seaborn`, `scikit-learn`, `shap`, `pytest`, `pytest-cov`).
2. **Automated Data Ingestion:** Dynamic retrieval of historical seismic records via official AFAD REST Web APIs (`deprem.afad.gov.tr/apiv2/event/filter`) with data lineage tracking (`../data/raw/afad_deprem_raw.csv`).
3. **Data Preprocessing & Feature Engineering:**
   - **Column Standardization:** Uniform schema mapping (`eventID`, `latitude`, `longitude`, `magnitude`, `depth`, `eventDate`).
   - **Data Cleaning & Type Casting:** Deduplication, datetime parsing, numerical conversion, invalid coordinate filtering, and missing metric handling.
   - **Advanced Feature Extraction:** Temporal parameters, regional seismic history, spatial density matrices, scaling, and time-windowed rolling averages outputted to `../data/processed/afad_deprem_clean.csv`.
4. **Machine Learning & Modeling:** Regression modeling (Linear Regression, Ridge, Random Forest Regressor, Gradient Boosting) using a strict **time-based split** to eliminate forward-looking data leakage, evaluated via MSE, RMSE, and $R^2$.
5. **Explainable AI (SHAP):** Model interpretability using SHAP (SHapley Additive exPlanations) to analyze feature importance and transparentize black-box model decisions.
6. **Scientific Statistical Modeling:** Gutenberg-Richter b-value magnitude distributions and Omori Law aftershock decay rate calculations.
7. **TDD & Quality Assurance:** Comprehensive unit, integration, and edge-case tests with Pytest (`test_data_processing.py`, `test_feature_engineering.py`, `test_models.py`, `test_edge_cases.py`), reaching **100% code coverage** verified via `pytest-cov` and automated via GitHub Actions CI/CD.

### 🛠️ Technical Stack
- **Language & Environment:** Python 3.11+, Jupyter Notebook
- **Data Source:** AFAD REST API (`deprem.afad.gov.tr`), Kandilli Archives
- **Data Processing & Analysis:** Pandas, NumPy, SciPy
- **Machine Learning & XAI:** Scikit-learn (Random Forest, Gradient Boosting, Ridge), SHAP
- **Testing & QA:** Pytest, Pytest-Cov (**100% Coverage**)
- **CI/CD & DevOps:** GitHub Actions (`ubuntu-latest`)

---

<a name="türkçe"></a>
## 🇹🇷 Türkçe Açıklama

> **⚠️ BİLİMSEL SORUMLULUK VE ÇERÇEVE NOTU**  
> Depremlerin zamanını veya tam konumunu önceden "tahmin etmek" bilimsel olarak henüz çözülmemiş bir problemdir. **SeismoPy bir deprem tahmin veya erken uyarı sistemi değildir.**  
> Proje; sismik veri kayıtlarından büyüklük kestirimi (regresyon), bölgesel sismik risk analizi (Gutenberg-Richter bağıntısı) ve artçı deprem sıklığı modifikasyonu (Omori Yasası) üzerine kurgulanmış **akademik ciddiyete sahip, açık kaynaklı, test odaklı (TDD) bir kütüphane ve araştırma çalışmasıdır.**

### 🎯 Projenin Amacı ve Konusu
Deprem analizi çalışmalarında ham verinin düzensizliği, eksik ölçümler ve makine öğrenmesi süreçlerinde zaman serilerine rastgele bölme (*random split*) uygulanması sonucu ortaya çıkan **veri sızıntıları (*data leakage*)** sıklıkla yapılan kritik hatalardır. **SeismoPy**; AFAD ve Kandilli Rasathanesi gibi resmi kaynaklardan çekilen verilerin işlenmesini, zaman serisi mantığına uygun özellik mühendisliği adımlarının otomatize edilmesini, Makine Öğrenmesi ve Açıklanabilir Yapay Zeka (XAI) prensipleriyle analiz edilmesini ve test odaklı (**TDD**) bir mimariyle doğrulanmasını amaçlar.

### 📌 Proje Kapsamı ve Süreçler
SeismoPy, tüm süreçleri Test Odaklı Geliştirme (TDD) prensipleriyle doğrulayarak **%100 kod kapsama oranına (code coverage)** ulaşan uçtan uca bir sismik veri hattı ve modüler araştırma kütüphanesidir:

1. **Ortam ve Bağımlılıkların Yönetimi:** Veri toplama, modelleme, XAI ve test otomasyonu için gerekli kütüphanelerin (`requests`, `pandas`, `numpy`, `scikit-learn`, `shap`, `pytest`, `pytest-cov` vb.) yönetimi.
2. **Otomatik Veri Toplama (Data Ingestion):** AFAD resmi REST Web API'si (`deprem.afad.gov.tr/apiv2/event/filter`) üzerinden ham verilerin izlenebilirlik (*data lineage*) ilkesiyle çekilmesi ve `../data/raw/afad_deprem_raw.csv` konumuna aktarılması.
3. **Veri Ön İşleme ve Öznitelik Mühendisliği:**
   - **Sütun Standardizasyonu:** API sütun isimlerinin (`eventID`, `latitude`, `longitude`, `magnitude`, `depth`, `eventDate`) standartlaştırılması.
   - **Veri Temizleme & Tip Dönüşümü:** Mükerrer verilerin elenmesi, zaman damgası dönüşümleri, geçersiz koordinat ve eksik verilerin temizlenmesi.
   - **Gelişmiş Öznitelik Türetimi:** Zaman parametrelerinin çıkarılması, bölgesel sismik geçmiş, zaman pencereli hareketli ortalamalar (*rolling averages*) ve alan yoğunluk matrislerinin oluşturulup `../data/processed/afad_deprem_clean.csv` dosyasına kaydedilmesi.
4. **Makine Öğrenmesi ve Modelleme:** Doğrusal ve ağaç tabanlı algoritmaların (Ridge, Random Forest, Gradient Boosting) **zaman tabanlı ayrım (time-based split)** uygulanarak eğitilmesi ve MSE, RMSE, $R^2$ metrikleriyle değerlendirilmesi.
5. **Açıklanabilir Yapay Zeka (SHAP Analizi):** **SHAP (SHapley Additive exPlanations)** yöntemi ile model kararlarının şeffaflaştırılması ve öznitelik önem düzeylerinin grafiksel analizi.
6. **İstatistiksel Sismik Modelleme:** Gutenberg-Richter b-değeri büyüklük dağılımları ve Omori Yasası artçı deprem sönümlenme oranlarının istatistiksel modüllemesi.
7. **Test Odaklı Geliştirme & Kalite Standartları:** Veri temizleme, öznitelik türetimi, model eğitimi ve uç durumların (*edge cases*) `pytest` test senaryolarıyla doğrulanması; `pytest-cov` ile **%100 kod kapsama oranına** ulaşılması ve GitHub Actions CI/CD entegrasyonu.

### 🛠️ Teknoloji Yığını
- **Dil & Ortam:** Python 3.11+, Jupyter Notebook
- **Veri Kaynağı:** AFAD REST API (`deprem.afad.gov.tr`), Kandilli Arşivleri
- **Veri İşleme & Analiz:** Pandas, NumPy, SciPy
- **Makine Öğrenmesi & XAI:** scikit-learn (Random Forest, Gradient Boosting, Ridge), SHAP
- **Test & Kalite (QA):** Pytest, Pytest-Cov (**%100 Kapsama**)
- **CI/CD & DevOps:** GitHub Actions (`ubuntu-latest`)

---

## 📌 Project Architecture / Proje Mimarisi

```text
SeismoPy/
├── .github/
│   └── workflows/
│       └── tests.yml                 # GitHub Actions CI/CD Pipeline
├── data/
│   ├── raw/                          # AFAD/Kandilli raw seismic logs
│   └── processed/                    # Cleaned & feature-engineered data
├── notebooks/                        # EDA, Gutenberg-Richter & Omori analysis notebooks
├── reports/
│   └── figures/                      # EDA, time-series, SHAP & performance plots
├── src/
│   ├── __init__.py
│   ├── data_processing.py            # Data ingestion, cleaning & filtering
│   ├── feature_engineering.py        # Moving averages & time-series features
│   └── models.py                     # Time-based split, ML modeling & SHAP routines
├── tests/
│   ├── __init__.py
│   ├── conftest.py                   # Pytest fixtures & mock datasets
│   ├── test_data_processing.py      # Data cleaning unit tests
│   ├── test_feature_engineering.py  # Time-series feature calculation tests
│   ├── test_models.py                # Time-based split & Data leakage tests
│   └── test_edge_cases.py            # Invalid coordinates, empty data & pipeline tests
├── .gitignore
├── pytest.ini                        # Pytest configuration
├── requirements.txt                  # Python dependencies
└── README.md                         # Documentation

🔬 Engineering Approach & Reliability / Mühendislik Yaklaşımı
Data Leakage Prevention / Data Leakage Önleme: Enforces time-based splitting instead of random splitting to ensure models trained on historical data are evaluated exclusively on future data. / Sismik zaman serilerinde rastgele ayırma yerine zaman tabanlı ayırma (time-based split) uygulanarak veri sızıntısı engellenmiştir.

Edge Case Management / Uç Durum Yönetimi: Automated filtering of invalid coordinates, missing magnitudes, and corrupted timestamps inside data_processing.py. / Hatalı koordinat, geçersiz tarih ve eksik magnitüd değerleri filtreler ile temizlenir.

🧪 Testing & CI/CD / Test & Otomasyon
# Run all test suites / Tüm testleri çalıştırmak için:
pytest

# Run with detailed output and verify 100% coverage / Detaylı çıktı ve %100 kapsama oranını doğrulamak için:
pytest -v -s --cov=src

🚀 1.Installation & Setup / Kurulum ve Çalıştırma
# Clone the Repository / Repozitoyu Klonlayın
git clone [https://github.com/USERNAME/SeismoPy.git](https://github.com/USERNAME/SeismoPy.git)
cd SeismoPy

# 2.Create & Activate Virtual Environment / Sanal Ortamı Oluşturun
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 3. Install Dependencies / Bağımlılıkları Yükleyin
pip install -r requirements.txt

# 4.Run Test Suite / Testleri Çalıştırın
pytest

📄 Lisans
Bu proje MIT Lisansı altında lisanslanmıştır.

👤 Developer / Geliştirici
Kerem Sert

Information Systems Engineering Student at Piri Reis University (3rd Year)

🌐 Portfolio: keremsert.com.tr
💼 LinkedIn: linkedin.com/in/keremsert
💻 GitHub: github.com/keremsert54

📄 License / Lisans
This project is licensed under the MIT License - © 2026 Kerem Sert
