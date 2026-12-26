# Ziyaretçi Yorumu Toplama ve Analiz Sistemi

Otel yorumlarını web sayfalarından toplayan, temizleyen, SQLite'ta saklayan ve özetleyen küçük bir Python veri hattı.

## Projenin geçmişi

TÜBİTAK 2209-A kapsamında desteklenen "Ziyaretçi Odaklı Büyük Veri Oluşturmaya Yönelik Bilgi Toplama ve Analiz Sistemi Tasarımı" projesinde (başvuru no: 1919B012334521) yer aldım. Çalışmayı proje ortağımla birlikte yürüttük.

**Bu depo orijinal proje kodu değildir.** Aynı yaklaşımın sıfırdan hazırlanmış, küçük ve bağımsız bir sürümüdür. TÜBİTAK'ın resmî bir yayını değildir.

## Nasıl çalışır?

| Adım | Dosya | Ne yapar? |
|---|---|---|
| 1. Örnek site | `yorum_analizi/ornek_site.py` | Kurgusal yorumlardan sayfalı bir HTML site üretir |
| 2. Toplama | `yorum_analizi/toplayici.py` | Selenium ile sayfaları gezer, Beautiful Soup ile yorumları ayıklar |
| 3. Temizleme | `yorum_analizi/temizleme.py` | Pandas ile puan ve tarihleri dönüştürür, bozuk ve tekrar eden kayıtları atar |
| 4. Saklama | `yorum_analizi/veritabani.py` | Yorumları SQLite'a yazar; aynı yorum ikinci kez eklenmez |
| 5. Analiz | `yorum_analizi/analiz.py` | Otel, ay ve konu özetlerini SQL ile çıkarır, grafik çizer |

## Çalıştırma

Python 3.10 veya üstü ve Google Chrome gerekir.

```bash
pip install -r requirements.txt
python calistir.py
```

Sonuçlar ve grafik `cikti/` klasörüne yazılır. Testler için: `python -m pytest`

## Örnek çıktı

305 kayıt toplanır, 5 tekrar ayıklanır, 300 yorum saklanır.

| Otel (kurgusal) | Yorum | Ortalama puan |
|---|---|---|
| Örnek Otel Yayla | 90 | 3.77 |
| Örnek Otel Deniz | 106 | 3.69 |
| Örnek Otel Şehir | 104 | 3.63 |

## Veri

Depodaki bütün oteller ve yorumlar kurgusaldır; sonuçlar gerçek otelleri anlatmaz. Kod gerçek bir siteye bağlanmaz. Gerçek bir sitede kullanmadan önce sitenin kullanım koşulları ve KVKK dikkate alınmalıdır.
