# 🌍 SeismoPy: Türkiye Deprem Verisi Üzerine İstatistiksel & ML Analiz Kütüphanesi

[![CI / Pytest & Coverage](https://github.com/keremsert54/SeismoPy/actions/workflows/tests.yml/badge.svg)](https://github.com/keremsert54/SeismoPy/actions)
![Python Version](https://img.shields.io/badge/python-3.11-blue.svg)
![Pytest](https://img.shields.io/badge/pytest-9.1.1-green.svg)
![License](https://img.shields.io/badge/license-MIT-orange.svg)

> **⚠️ BİLİMSEL SORUMLULUK VE ÇERÇEVE NOTU**  
> Depremlerin zamanını veya tam konumunu önceden "tahmin etmek" bilimsel olarak henüz çözülmemiş bir problemdir. **SeismoPy bir deprem tahmin veya erken uyarı sistemi değildir.**  
> Proje; sismik veri kayıtlarından büyüklük kestirimi (regresyon), bölgesel sismik risk analizi (Gutenberg-Richter bağıntısı) ve artçı deprem sıklığı modifikasyonu (Omori Yasası) üzerine kurgulanmış **akademik ciddiyete sahip, veri odaklı bir kütüphane ve araştırma çalışmasıdır.**

---

## 🎯 Projenin Amacı ve Konusu

Deprem analizi çalışmalarında ham verinin düzensizliği, eksik ölçümler ve makine öğrenmesi süreçlerinde zaman serilerine rastgele bölme (*random split*) uygulanması sonucu ortaya çıkan **veri sızıntıları (*data leakage*)** sıklıkla yapılan kritik hatalardır.

**SeismoPy**; AFAD ve Kandilli Rasathanesi gibi resmi sismik veri kaynaklarından çekilen verilerin işlenmesi, zaman serisi mantığına uygun özellik mühendisliği adımlarının otomatize edilmesi ve test odaklı (**TDD**) bir mimariyle analiz edilmesini amaçlar.

### Proje Neleri Kapsar?
1. **Sismik Kayıt Büyüklük Kestirimi (Regresyon):** Deprem parametreleri (konum, derinlik, bölgesel sismik geçmiş vb.) verildiğinde sinyal/kayıt verisinden büyüklük ($M_w$) çıkarımı.
2. **Bölgesel Risk Analizi (Gutenberg-Richter $b$-değeri):** $\log(N) = a - bM$ formülü ile Türkiye'deki farklı fay hatlarının (Marmara, Ege, Doğu Anadolu) büyüklük/dağılım istatistiklerinin modüllenmesi.
3. **Artçı Deprem Modellemesi (Omori Yasası):** Ana şok sonrası artçı sarsıntıların zaman içerisindeki sönümlenme sıklığının $n(t) = \frac{K}{(t+c)^p}$ ile modellenmesi.

---

## 🛠️ Teknoloji Yığını

| Katman | Teknoloji / Araç |
| :--- | :--- |
| **Dil & Ortam** | Python 3.11+, Jupyter Notebook |
| **Veri Kaynağı** | AFAD API (`deprem.afad.gov.tr`), Kandilli Arşivleri |
| **Veri İşleme & Analiz** | Pandas, NumPy, SciPy (İstatistiksel modelleme) |
| **Makine Öğrenmesi** | scikit-learn (Random Forest, Gradient Boosting, Ridge Regression) |
| **Test & Kalite (QA)** | Pytest 9.1+, Pytest-Cov (Coverage takibi) |
| **CI/CD** | GitHub Actions (`ubuntu-latest`) |

---

## 📌 Proje Mimarisi & Dizin Yapısı

Proje; veri yönetimi, analiz notebook'ları, iş mantığı (`src/`), test senaryoları (`tests/`) ve CI/CD akışlarının ayrıştırıldığı modüler bir dizin yapısına sahiptir:

```text
SeismoPy/
├── .github/
│   └── workflows/
│       └── tests.yml                # GitHub Actions CI/CD Pipeline
├── data/
│   ├── raw/                         # AFAD/Kandilli'den gelen ham sismik veriler
│   └── processed/                   # Temizlenmiş ve özellik mühendisliği uygulanmış veriler
├── notebooks/                       # EDA, Gutenberg-Richter & Omori analiz notebook'ları
├── reports/
│   └── figures/                     # EDA, zaman serisi ve model performans grafikleri
├── src/
│   ├── __init__.py
│   ├── data_processing.py           # AFAD/Kandilli veri temizleme ve filtreleme
│   ├── feature_engineering.py       # Hareketli ortalamalar (moving avg) & zaman özellikleri
│   └── models.py                    # Zaman tabanlı ayrım (time-based split) & ML modelleri
├── tests/
│   ├── __init__.py
│   ├── conftest.py                  # Pytest fikstürleri ve mock sismik veriler
│   ├── test_data_processing.py      # Veri temizleme modülü birim testleri
│   ├── test_feature_engineering.py  # Zaman serisi özellik hesaplama testleri
│   ├── test_models.py               # Time-based split & Data leakage engelleme testleri
│   └── test_edge_cases.py           # Boş veri, geçersiz koordinat ve pipeline testleri
├── .gitignore
├── pytest.ini                       # Pytest yapılandırma konfigürasyonu
├── requirements.txt                 # Proje bağımlılıkları
└── README.md                        # Dokümantasyon

🔬 Mühendislik Yaklaşımı & Veri Güvenilirliği
Data Leakage Önleme: Sismik zaman serisi verilerinde rastgele ayırma (random split) yerine zaman tabanlı ayırma (time-based split) uygulanarak geçmiş verilerle eğitilen modellerin gelecek veriler üzerinde sınanması garanti edilmiştir.

Uç Durum (Edge Case) Yönetimi: Hatalı koordinat, geçersiz tarih ve eksik magnitüd değerleri data_processing.py tarafından filtreler ile temizlenmektedir.

🧪 Test & CI/CD Otomasyonu
Projedeki iş mantıkları pytest ile yazılmış 9 farklı test senaryosu ile doğrulanmaktadır.
# Tüm test paketini koşturmak için:
pytest

# Detaylı çıktı ve kapsama oranını (coverage) görmek için:
pytest -v -s --cov=src

🚀 Kurulum & Çalıştırma
# 1. Repoyu klonlayın
git clone [https://github.com/USERNAME/SeismoPy.git](https://github.com/USERNAME/SeismoPy.git)
cd SeismoPy

# 2. Sanal ortamı oluşturun ve aktifleştirin
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

📄 Lisans
Bu proje MIT Lisansı altında lisanslanmıştır.

# 3. Bağımlılıkları yükleyin
pip install -r requirements.txt

# 4. Testleri çalıştırın
pytest
