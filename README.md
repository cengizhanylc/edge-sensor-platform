
# Edge Sensor Platform

**Raspberry Pi 5 üzerinde Linux tabanlı sensör verisi toplama ve izleme sistemi.**

Bu proje, Raspberry Pi 5 ve Raspberry Pi OS Lite kullanılarak sıcaklık ve nem verilerinin toplanmasını, işlenmesini, saklanmasını ve web arayüzü üzerinden izlenmesini amaçlamaktadır.

Proje kapsamında Linux işletim sistemi yönetimi, Bash programlama, Python tabanlı API geliştirme, SQLite veri saklama ve Linux servis yönetimi konuları uygulamalı olarak ele alınmaktadır.

## 1. Projenin Amaçları

- Sensörlerden sıcaklık ve nem ölçümleri toplamak.
- Bash betikleri aracılığıyla ölçüm verilerini işlemek.
- HTTP üzerinden FastAPI servisine veri göndermek.
- Ölçümleri SQLite veritabanında zaman bilgisiyle saklamak.
- Ölçüm değerlerine göre eşik uyarısı oluşturmak.
- Verileri web paneli üzerinden grafiklerle görüntülemek.
- Uygulamayı Linux açılışında otomatik çalıştırmak.
- Eksik veri, geçersiz ölçüm ve bağlantı kesilmesi durumlarını test etmek.

## 2. Sistem Mimarisi

Hedeflenen sistem mimarisi:

```text
             Raspberry Pi 5
          Raspberry Pi OS Lite
                    |
                    v
          Bash Sensor Collector
                    |
                    | HTTP POST
                    v
              FastAPI
                    |
              Pydantic
             Veri Kontrolü
                    |
                    v
                SQLite
                    |
                    v
           Web Dashboard
                    |
                    v
           Yerel Ağ Kullanıcıları
```

### Bileşenler

| Bileşen | Teknoloji | Görev |
|---|---|---|
| İşletim sistemi | Raspberry Pi OS Lite | Uygulama platformu |
| Veri toplama | Bash | Sensör ölçümlerini alma ve gönderme |
| HTTP iletişimi | curl | API ile haberleşme |
| Backend | Python / FastAPI | Verileri alma ve işleme |
| Veri doğrulama | Pydantic | Ölçüm sınırlarını kontrol etme |
| Veritabanı | SQLite3 | Ölçüm geçmişini saklama |
| Frontend | HTML / CSS / JavaScript | Kullanıcı arayüzü |
| Grafik | Chart.js | Ölçüm verilerini görselleştirme |
| Servis yönetimi | systemd | Otomatik başlatma ve süreç yönetimi |

## 3. Mevcut API Özellikleri

Backend aşağıdaki endpoint'leri sunmaktadır:

| Endpoint | Metot | Açıklama |
|---|---|---|
| `/api/health` | GET | API sağlık kontrolü |
| `/api/readings` | POST | Yeni ölçüm kaydı |
| `/api/readings` | GET | Ölçüm geçmişi |
| `/api/readings/latest` | GET | Son ölçüm |
| `/api/stats` | GET | Ölçüm istatistikleri |

Örnek veri:

```json
{
  "temperature": 24.7,
  "humidity": 51.2
}
```

### Ölçüm Kontrolleri

- Sıcaklık aralığı: -40 °C ile 85 °C.
- Nem aralığı: %0 ile %100.
- Alarm eşiği: 30 °C ve üzeri.

## 4. Proje Dosya Yapısı

```text
edge-sensor-platform/
│
├── backend/
│   ├── main.py
│   ├── db.py
│   ├── requirements.txt
│   └── README.md
│
├── web/
│   ├── index.html
│   ├── style.css
│   ├── chart.js
│   └── README.md
│
├── collector/
│   └── README.md
│
├── scripts/
│   └── README.md
│
├── systemd/
│   └── README.md
│
├── docs/
│   └── README.md
│
├── .gitignore
└── README.md
```

SQLite veritabanı ve Python sanal ortamı çalışma sırasında oluşturulur; Git deposunda tutulmaz.

## 5. Geliştirme Durumu

| Modül | Durum |
|---|---|
| FastAPI backend | Tamamlandı |
| SQLite veri saklama | Tamamlandı |
| Web dashboard | Tamamlandı |
| Bash sensör toplama | Geliştiriliyor |
| Sensör simülasyonu | Planlandı |
| Fiziksel sensör entegrasyonu | Planlandı |
| systemd servisleri | Planlandı |
| Linux hata ve bağlantı testleri | Planlandı |
| Otomatik yedekleme | Planlandı |

## 6. Kurulum

Raspberry Pi üzerinde proje klasörüne girildikten sonra backend sanal ortamı oluşturulur:

```bash
cd backend

python3 -m venv .venv

source .venv/bin/activate

pip install -r requirements.txt
```

Uygulamayı başlatmak için:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

Web paneli:

`http://RPI-IP-ADRESI:8000`

API dokümantasyonu:

`http://RPI-IP-ADRESI:8000/docs`

## 7. Güvenlik

Mevcut sürümde API-Key ve kullanıcı kimlik doğrulaması bulunmamaktadır.

Uygulama güvenilir yerel ağ ortamında kullanılmalıdır. İnternet üzerinden erişim sağlanmadan önce kimlik doğrulama ve erişim güvenliği ele alınmalıdır.

## 8. Teknik Dokümantasyon

Projenin her modülü kendi README dosyasıyla açıklanmaktadır.

`docs/` klasörü; mimari, veri akışı, Linux yönetimi, kurulum, test ve sunum dokümantasyonlarını içerecektir.

## 9. Projenin Öğrenme Kazanımları

- Linux dosya sistemi ve kullanıcı yönetimi
- Bash programlama ve otomasyon
- Linux süreç ve servis yönetimi
- HTTP tabanlı veri iletişimi
- Python API geliştirme
- SQLite veritabanı yönetimi
- Sensör verilerinin işlenmesi
- Hata yönetimi ve sistem testi
