# 🌍 SeismoPy

**Türkiye sismik katalog verisi için test odaklı, veri sızıntısına karşı korumalı bir makine öğrenmesi hattı.**

[![CI](https://github.com/keremsert54/SeismoPy/actions/workflows/tests.yml/badge.svg)](https://github.com/keremsert54/SeismoPy/actions)
![Python](https://img.shields.io/badge/python-3.11-blue.svg)
![Coverage](https://img.shields.io/badge/coverage-100%25-brightgreen.svg)
![License](https://img.shields.io/badge/license-MIT-orange.svg)

[🇬🇧 English](README.md) | 🇹🇷 **Türkçe**

> **⚠️ Bilimsel not ve kapsam**
> Depremlerin zamanını veya yerini önceden tahmin etmek bilimsel olarak çözülmemiş bir problemdir. **SeismoPy bir deprem tahmin veya erken uyarı sistemi değildir.**
> Proje; sismik katalog verilerini makine öğrenmesi ve açıklanabilir yapay zekâ ile işleyen, yöntemsel doğruluğa ve teste önem veren, açık kaynaklı bir araştırma kütüphanesidir.

---

## Proje neden var?

Deprem katalogları düzensizdir: eksik ölçümler, tutarsız koordinatlar, değişen kayıt yoğunluğu. Üstüne, zaman sıralı olayları rastgele bölen pek çok makine öğrenmesi çalışmasında model eğitim sırasında "geleceği görür". Bu sessiz **veri sızıntısı**, iyi görünen ama anlamsız sonuçlar üretir.

SeismoPy bunun tersini yapar. Hattın her adımı, modelin yalnızca eğitim verisinden **sonra** gerçekleşen olaylarda değerlendirilmesini sağlayacak şekilde kurulmuştur ve bu davranış testlerle doğrulanır.

## Hat (pipeline) özeti

```mermaid
flowchart LR
    A[AFAD REST API] --> B[Veri çekme<br/>data/raw]
    B --> C[Temizleme ve<br/>doğrulama]
    C --> D[Öznitelik mühendisliği<br/>data/processed]
    D --> E[Zaman bazlı<br/>train/test ayrımı]
    E --> F[Regresyon modelleri<br/>Ridge · RF · GB]
    F --> G[Değerlendirme<br/>MSE · RMSE · R²]
    F --> H[SHAP<br/>açıklanabilirlik]
    C --> I[İstatistiksel analiz<br/>Gutenberg-Richter · Omori]
```

## Temel tasarım kararları

| Karar | Neden önemli? |
|---|---|
| Rastgele yerine **zaman bazlı ayrım** | İleriye dönük veri sızıntısını engeller; model yalnızca gelecekteki olaylarda değerlendirilir |
| **Otomatik sızıntı ve uç durum testleri** (`test_models.py`, `test_edge_cases.py`) | Ayrım mantığı ve hata senaryoları (geçersiz koordinat, boş veri, bozuk zaman damgası) varsayılmaz, doğrulanır |
| **Ham → işlenmiş veri izlenebilirliği** | Her dönüşüm, AFAD'dan gelen ilk yanıttan model girdisine kadar izlenebilir |
| **SHAP ile açıklanabilirlik** | Modele kara kutu gibi bakmak yerine özelliklerin katkısı incelenebilir |
| **ML ile birlikte klasik istatistiksel sismoloji** | Gutenberg-Richter b-değeri ve Omori artçı sönümlenmesi, ML sonuçlarını alan bilgisiyle bağlar |

## Özellikler

**Test edilen kütüphane (`src/`)**

1. **Veri temizleme:** Geçersiz tarihleri, geçersiz koordinat ve büyüklükleri eler; boş veya tamamen geçersiz girdiyi yönetir.
2. **Öznitelik mühendisliği:** Zaman pencereli hareketli ortalamalar (tek satırlık uç durum dahil).
3. **Zaman bazlı ayrım ve regresyon modelleri:** Sızıntı kontrolü yapılan ayrım ve tahmin aralığı doğrulanan modeller.
4. **Kalite güvencesi:** Pytest ile birim, entegrasyon ve uç durum testleri; `pytest-cov` ile doğrulanmış **`src/` için %100 satır kapsamı** ve her push'ta GitHub Actions ile çalışan CI.

**Analiz süreci**

- Resmi AFAD REST API'sinden (`deprem.afad.gov.tr/apiv2/event/filter`) veri toplama ve ham → işlenmiş veri izlenebilirliği
- 7 ve 30 günlük hareketli ortalamalarla büyüklüğün zamansal analizi
- Regresyon modelleri: Linear Regression, Ridge, Random Forest ve Gradient Boosting; MSE, RMSE ve R² ile değerlendirme
- SHAP ile öznitelik önem analizi
- Mekânsal kümelere göre Gutenberg-Richter b-değeri tahmini
- Omori Yasası ile artçı deprem sönümlenme analizi (geliştirme aşamasında)

## Veri

| Öğe | Ayrıntı |
|---|---|
| Kaynak | AFAD deprem kataloğu (resmi REST API) |
| Ham dosya | `data/raw/afad_deprem_raw.csv` |
| İşlenmiş dosya | `data/processed/afad_deprem_clean.csv` |
| Boyut ve dönem | yaklaşık 214.000 olay, Ağustos 2021 – Temmuz 2026 |
| Temel sütunlar | `EventID`, `Date` (A/G/YYYY s:dd:ss AM/PM), `Latitude`, `Longitude`, `Depth`, `Magnitude`, `Type`, `Rms`, `Location`, `Province`, `District`, `Neighborhood` |
| Türetilen model özellikleri | `Year`, `Month`, `Day`, `Hour`, `City_Freq` (il sıklığı, yalnızca eğitim setinden hesaplanır), hareketli ortalamalar |

## Sonuçlar

**Model karşılaştırması**

Kronolojik %80/%20 ayrım: modeller 171.534 olayla (Ağu 2021 – Eyl 2025) eğitilmiş, sonraki 42.884 olayda (Eyl 2025 – Tem 2026) değerlendirilmiştir. Varsayılan hiperparametreler kullanılmış, ayar yapılmamıştır. Tekrar üretmek için: `python scripts/evaluate_models.py`

| Model | MSE | RMSE | R² |
|---|---|---|---|
| Baseline (eğitim ortalaması) | 0.3690 | 0.6074 | -0.0962 |
| Linear Regression | 0.3335 | 0.5775 | 0.0092 |
| Ridge | 0.3335 | 0.5775 | 0.0092 |
| Random Forest | 0.2840 | 0.5330 | 0.1561 |
| **Gradient Boosting** | **0.2814** | **0.5305** | **0.1640** |

*Ablasyon: takvim özellikleri olmadan (Year, Month, Day, Hour)*

| Model | MSE | RMSE | R² |
|---|---|---|---|
| Baseline (eğitim ortalaması) | 0.3690 | 0.6074 | -0.0962 |
| Linear Regression | 0.3399 | 0.5830 | -0.0099 |
| Ridge | 0.3399 | 0.5830 | -0.0099 |
| Random Forest | 0.3182 | 0.5641 | 0.0546 |
| Gradient Boosting | 0.2885 | 0.5371 | 0.1430 |

**Sonuçlar nasıl okunmalı?**

- Gradient Boosting en iyi modeldir ve RMSE'yi baseline'a göre yaklaşık %13 düşürür. Açıklanan varyans mütevazıdır (R² ≈ 0.16). Bu beklenen bir durumdur: tek bir depremin büyüklüğü konumu, derinliği ve zamanı ile belirlenemez. Bu durum yukarıdaki kapsam notuyla da uyumludur.
- Baseline'ın R² değeri negatiftir, çünkü test dönemindeki ortalama büyüklük eğitim dönemindekinden farklıdır (aşağıdaki hareketli ortalama grafiğinde düşüş eğilimi görülür). Rastgele ayrım bu dağılım kaymasını gizlerdi; ayrımın zaman bazlı olmasının nedeni tam olarak budur.
- Takvim özellikleri çıkarıldığında performans düşer, özellikle Random Forest'ta (R² 0.156 → 0.055). Bu özellikler fiziksel bir ilişkiden çok katalogdaki zamansal kaymayı yakalıyor olabilir, bu yüzden dikkatle yorumlanmalıdır.

**Keşifsel analiz: zamana göre büyüklük**

Günlük ortalama büyüklük ve 7 ile 30 günlük hareketli ortalamalar. Keskin tepeler artçı yoğunluklu dönemlere karşılık gelir (örneğin 2023 başındaki tepe, Şubat 2023 Kahramanmaraş depremlerini izler).

![Hareketli ortalamalı günlük ortalama büyüklük](reports/figures/magnitude_rolling_average.png)

**Model açıklanabilirliği (SHAP, Random Forest)**

SHAP özet grafiği, her özelliğin modelin büyüklük kestirimini nasıl yukarı veya aşağı ittiğini gösterir. SHAP, modelin neye dayandığını anlatır; fiziksel veya nedensel bir ilişkiyi göstermez.

![SHAP özet grafiği](reports/figures/shap_summary_rf.png)

**Mekânsal kümelere göre Gutenberg-Richter b-değeri** (Mc = 2.5)

Her mekânsal küme için tahmin edilen b-değerleri, küresel tektonik ortalama olan b ≈ 1.0 ile karşılaştırılmıştır.

![Kümelere göre Gutenberg-Richter b-değeri](reports/figures/gutenberg_richter_by_cluster.png)

## Proje yapısı

```text
SeismoPy/
├── .github/workflows/
│   └── tests.yml                    # GitHub Actions CI hattı
├── data/
│   ├── raw/                         # Ham AFAD sismik kayıtları
│   └── processed/                   # Temizlenmiş, öznitelikleri üretilmiş veri
├── notebooks/                       # EDA, Gutenberg-Richter ve Omori analizleri
├── reports/figures/                 # EDA, zaman serisi, SHAP ve performans grafikleri
├── src/
│   ├── data_processing.py           # Veri çekme, temizleme ve filtreleme
│   ├── feature_engineering.py       # Hareketli ortalama ve zaman serisi öznitelikleri
│   └── models.py                    # Zaman bazlı ayrım, ML modelleri ve SHAP
├── tests/
│   ├── conftest.py                  # Fixture'lar ve sahte veri setleri
│   ├── test_data_processing.py      # Temizleme testleri
│   ├── test_feature_engineering.py  # Öznitelik hesaplama testleri
│   ├── test_models.py               # Zaman bazlı ayrım ve sızıntı testleri
│   └── test_edge_cases.py           # Geçersiz koordinat, boş veri, hat testi
├── scripts/
│   └── evaluate_models.py           # Model karşılaştırma tablosunu üretir
├── pytest.ini
├── requirements.txt
├── README.md
└── README.tr.md                     # Ayrıntılı Türkçe dokümantasyon
```

## Kurulum ve çalıştırma

```bash
# 1. Repoyu klonlayın
git clone https://github.com/keremsert54/SeismoPy.git
cd SeismoPy

# 2. Sanal ortam oluşturup etkinleştirin
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS / Linux

# 3. Bağımlılıkları yükleyin
pip install -r requirements.txt

# 4. Testleri çalıştırın
pytest
```

## Test

```bash
pytest                          # tüm testleri çalıştırır
pytest -v -s --cov=src          # ayrıntılı çıktı ve kapsam raporu (9 test, src/ için %100 satır kapsamı)
```

## Sınırlılıklar ve gelecek çalışmalar

- Görev, katalogdan türetilen özelliklerle büyüklük regresyonudur. En iyi modelin açıkladığı varyans mütevazıdır (R² ≈ 0.16); bu çalışma geçmiş veri üzerinde bir modelleme egzersizidir, tahmin aracı değildir.
- Modeller varsayılan hiperparametrelerle eğitilmiştir. Takvim özellikleri (Year, Month, Day, Hour) skoru artırır ancak büyük olasılıkla fiziği değil katalog kaymasını yansıtır.
- Sonuçlar tek bir kataloğa (AFAD) dayanır. Katalog tamlığı ve büyüklük türü zamanla değişebilir; bu durum Gutenberg-Richter b-değeri gibi istatistikleri etkiler.
- Planlananlar: daha güçlü baseline'lar, zaman serisi çapraz doğrulama, hiperparametre ayarı ve ek kataloglar (örneğin Kandilli).

## Teknoloji yığını

Python 3.11 · Pandas · NumPy · SciPy · scikit-learn · SHAP · Matplotlib · Seaborn · Pytest · pytest-cov · GitHub Actions · Jupyter

## Atıf

```bibtex
@software{sert2026seismopy,
  author = {Sert, Kerem},
  title  = {SeismoPy: A Test-Driven Machine Learning Pipeline for Turkish Seismic Data},
  year   = {2026},
  url    = {https://github.com/keremsert54/SeismoPy}
}
```

## Geliştirici

**Kerem Sert**, Piri Reis Üniversitesi Bilişim Sistemleri Mühendisliği öğrencisi
🌐 [keremsert.com.tr](https://keremsert.com.tr) · 💼 [LinkedIn](https://linkedin.com/in/keremsert) · 💻 [GitHub](https://github.com/keremsert54)

## Lisans

Bu proje MIT Lisansı altında lisanslanmıştır. © 2026 Kerem Sert