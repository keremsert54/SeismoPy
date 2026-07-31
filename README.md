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
## 📌 Proje Kapsamı (Project Scope)

Bu proje; Türkiye ve yakın çevresindeki sismik verileri otomatik olarak toplayan, temizleyen, gelişmiş öznitelik mühendisliği yöntemleriyle zenginleştiren, **makine öğrenmesi (Machine Learning) modelleri** ile deprem parametrelerini tahminleyen, **SHAP analizi** ile model kararlarını açıklanabilir kılan ve tüm bu süreçleri **Test Odaklı Geliştirme (TDD)** prensipleriyle doğrulayan uçtan uca bir **sismik veri hattı ve modüler araştırma kütüphanesidir**.

Proje kapsamında gerçekleştirilen temel süreçler şunlardır:

### 1. Ortam ve Bağımlılıkların Yönetimi
* Veri toplama, ön işleme, öznitelik mühendisliği, modelleme, açıklanabilir yapay zeka ve test otomasyonu süreçleri için gerekli temel Python kütüphaneleri (`requests`, `pandas`, `numpy`, `matplotlib`, `seaborn`, `scikit-learn`, `shap`, `pytest`, `pytest-cov`) proje ortamına dahil edilmiştir.

### 2. Otomatik Veri Toplama (Data Ingestion)
* **AFAD (Afet ve Acil Durum Yönetimi Başkanlığı)** resmi Web API'si (`deprem.afad.gov.tr/apiv2/event/filter`) kullanılarak son 5 yıla ait geçmiş sismik veriler dinamik olarak çekilmektedir.
* Çekilen ham veriler, veri izlenebilirliğini (*data lineage*) korumak adına `../data/raw/afad_deprem_raw.csv` dizinine kaydedilmektedir.

### 3. Veri Ön İşleme ve Öznitelik Mühendisliği (Data Preprocessing & Feature Engineering)
* **Sütun Standardizasyonu:** API'den farklı format veya dillerde gelebilecek sütun adları (`eventID`, `latitude`, `longitude`, `magnitude`, `depth`, `eventDate`) standart hale getirilmektedir.
* **Veri Temizleme & Tip Dönüşümü:** Mükerrer (*duplicate*) veriler elenmekte, zaman damgaları `datetime` tipine, sismik ölçümler sayısal veri tiplerine dönüştürülmekte ve eksik veri barındıran satırlar temizlenmektedir.
* **Gelişmiş Öznitelik Mühendisliği:**
  * Zaman serisine uygun olarak tarih/zaman parametrelerinin çıkarılması (yıl, ay, gün, saat vb.).
  * Bölgesel sismik geçmiş, zaman pencereli hareketli ortalamalar (*rolling averages*) ve alan yoğunluk matrislerinin türetilmesi.
  * Modellerin başarısını artırmak için veri ölçekleme (*scaling*) ve dönüştürme adımlarının uygulanması.
* Temizlenen ve zenginleştirilen veri seti `../data/processed/afad_deprem_clean.csv` konumuna aktarılmaktadır.

### 4. Makine Öğrenmesi ve Modelleme (Machine Learning & Modeling)
Toplanan sismik parametreler (konum, derinlik, zaman vb.) üzerinden kestirim yapmak amacıyla regresyon modelleri kurgulanmıştır:
* **Çoklu Model Uygulaması:** Doğrusal ve ağaç tabanlı algoritmaların (**Lineer Regresyon**, **Random Forest Regressor** vb.) sismik veriler üzerindeki performansları eğitilmiştir.
* **Zaman Tabanlı Ayrım (Time-based Split):** Veri sızıntısını (*data leakage*) önlemek adına veriler zaman sırasına göre eğitim (*train*) ve test kümelerine ayrılmıştır.
* **Performans Değerlendirmesi:** Modellerin tahmin başarısı **MSE**, **RMSE** ve **$R^2$** metrikleriyle kıyaslanmıştır.

### 5. Açıklanabilir Yapay Zeka (Explainable AI - SHAP Analizi)
* **Model Kararlarının Şeffaflaştırılması:** Makine öğrenmesi modellerinin "kara kutu" olmaktan çıkarılması adına **SHAP (SHapley Additive exPlanations)** yöntemi kullanılmıştır.
* **Özellik Önemi (Feature Importance):** Hangi sismik ve coğrafi parametrelerin tahmin çıktısı üzerinde ne kadar baskın/etkili olduğu grafiksel olarak analiz edilmiş ve raporlanmıştır.

### 6. Test Odaklı Geliştirme & Kalite Standartları (TDD & Quality Assurance)
* **Birim ve Entegrasyon Testleri (Pytest):** Veri temizleme adımları (`test_data_processing.py`), öznitelik türetimi (`test_feature_engineering.py`), model eğitimi ve uç durumlar (*edge cases* - hatalı koordinat, boş veri vb.) `pytest` ile yazılmış modüler test senaryoları ile doğrulanmaktadır.
* **Data Leakage Koruması:** Zaman tabanlı veri ayırma ve öznitelik türetim mantığı otomatik testlerle denetlenerek geleceğe ait bilginin modele sızması engellenmiştir.
* **Kod Kapsama Oranı (Code Coverage):** `pytest-cov` ile kod tabanının test kapsama oranı takip edilerek iş mantıklarının doğruluğu garanti altına alınmaktadır.
* **CI/CD Entegrasyonu:** GitHub Actions otomasyonu sayesinde repoya gönderilen her kod güncellemesinde (*push/pull request*) testlerin otomatik olarak koşturulması sağlanmaktadır.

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
