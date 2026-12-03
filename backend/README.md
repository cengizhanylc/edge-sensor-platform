
# Backend – FastAPI ve SQLite

## 1. Modülün Amacı

Backend modülü, Raspberry Pi 5 üzerinde çalışan sensör izleme sisteminin veri işleme katmanıdır.

Temel görevleri:

- Sensör ölçümlerini HTTP üzerinden kabul etmek.
- Gelen verilerin doğruluğunu kontrol etmek.
- Sıcaklık eşik değerine göre alarm durumu oluşturmak.
- Ölçümleri SQLite veritabanına kaydetmek.
- Son ölçümleri ve geçmiş verileri web arayüzüne sunmak.
- Belirli zaman aralıklarına ait istatistikleri hesaplamak.

## 2. Kullanılan Teknolojiler

| Teknoloji | Kullanım |
|---|---|
| Python | Uygulama geliştirme dili |
| FastAPI | HTTP API altyapısı |
| Pydantic | Gelen verilerin doğrulanması |
| SQLite3 | Kalıcı veri saklama |
| Uvicorn | ASGI uygulama sunucusu |

SQLite, Python'un standart kütüphanesindeki `sqlite3` modülü üzerinden kullanılır.

## 3. Dosya Yapısı

```text
backend/
├── main.py
├── db.py
├── requirements.txt
└── README.md
```

- `main.py`: API endpoint'leri, veri doğrulama, alarm kontrolü ve statik web dosyalarının sunulması.
- `db.py`: SQLite bağlantısı, tablo oluşturma ve veritabanı sorguları.
- `requirements.txt`: Python bağımlılıkları.

## 4. API Endpoint'leri

| Endpoint | HTTP | Açıklama |
|---|---|---|
| `/api/health` | GET | API çalışma durumunu kontrol eder. |
| `/api/readings` | POST | Yeni sensör ölçümü kaydeder. |
| `/api/readings` | GET | Ölçüm geçmişini getirir. |
| `/api/readings/latest` | GET | En son ölçümü getirir. |
| `/api/stats` | GET | Belirlenen zaman aralığındaki istatistikleri getirir. |

### 4.1. Sensör Verisi Gönderme

`POST /api/readings`

Örnek istek:

```json
{
  "temperature": 24.7,
  "humidity": 51.2
}
```

Örnek yanıt:

```json
{
  "id": 1,
  "temperature": 24.7,
  "humidity": 51.2,
  "is_alarm": false
}
```

### 4.2. Veri Doğrulama

Pydantic kullanılarak ölçüm değerleri kontrol edilir.

| Ölçüm | Minimum | Maksimum |
|---|---:|---:|
| Sıcaklık | -40 °C | 85 °C |
| Nem | %0 | %100 |

Belirlenen sınırlar dışındaki ölçümler API tarafından reddedilir.

### 4.3. Eşik Kontrolü

Sıcaklık alarm eşiği:

`TEMP_ALARM_THRESHOLD = 30.0`

Sıcaklık 30 °C veya üzerindeyse alarm durumu oluşturulur.

## 5. Veritabanı Yapısı

Veritabanında `readings` isimli bir tablo bulunur.

| Alan | Tür | Açıklama |
|---|---|---|
| id | INTEGER | Birincil anahtar |
| temperature | REAL | Sıcaklık ölçümü |
| humidity | REAL | Nem ölçümü |
| is_alarm | INTEGER | Alarm durumu |
| created_at | TEXT | Kayıt zamanı |

### SQLite Yapılandırması

Uygulama aşağıdaki SQLite özelliklerini kullanır:

- WAL (Write-Ahead Logging): Yazma işlemlerinin günlük üzerinden yönetilmesi.
- `synchronous=NORMAL`: Performans ve dayanıklılık arasında denge.
- Index: Kayıt zamanına göre sorguları hızlandırma.
- Parametreli SQL sorguları: SQL enjeksiyonu riskini azaltma.

Veritabanı mevcut geliştirme yapısında `backend/sensor.db` konumunda oluşturulur.

Üretim ortamında veritabanı konumu yapılandırılabilir hale getirilecek ve kaynak kodlarından ayrılacaktır.

## 6. Veri İşleme Akışı

```mermaid
flowchart TD
    A[Bash Sensör Toplama] --> B[HTTP POST]
    B --> C[FastAPI]
    C --> D[Pydantic Doğrulama]
    D --> E{Ölçüm Geçerli mi?}
    E -->|Hayır| F[HTTP 422]
    E -->|Evet| G[Eşik Kontrolü]
    G --> H[SQLite]
    H --> I[HTTP 201]
```

## 7. Kurulum

Projenin ana dizininden backend klasörüne geçilir:

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 8. Uygulamayı Çalıştırma

Backend klasöründeyken:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

Uygulama varsayılan olarak 8000 portunda hizmet verir.

API dokümantasyonu:

`http://localhost:8000/docs`

Sağlık kontrolü:

`http://localhost:8000/api/health`

## 9. Test

Sağlık kontrolü:

```bash
curl http://localhost:8000/api/health
```

Ölçüm gönderme:

```bash
curl -X POST http://localhost:8000/api/readings \
-H "Content-Type: application/json" \
-d '{"temperature":24.7,"humidity":51.2}'
```

## 10. Güvenlik ve Sınırlamalar

Mevcut sürümde API-Key veya kullanıcı kimlik doğrulaması bulunmamaktadır.

Bu nedenle uygulama internete doğrudan açık bir servis olarak kullanılmamalıdır. Ağ erişimi ve kimlik doğrulama üretim aşamasında ele alınacaktır.

## 11. Linux İşletim Sistemiyle İlişkisi

Bu modül aşağıdaki Linux konularını uygulamalı olarak kullanır:

- Python sanal ortam yönetimi.
- Süreç ve servis yönetimi.
- Dosya izinleri.
- SQLite dosya yönetimi.
- Log ve hata takibi.
- HTTP üzerinden yerel ağ iletişimi.
