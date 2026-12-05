# Test Planı ve Doğrulama (Test Plan)

## 1. Amaç

Bu belge, Edge Sensor Platform sisteminin doğru çalıştığını doğrulamak ve olası hata durumlarını değerlendirmek için uygulanacak test senaryolarını tanımlar.

Testler; veri üretimi, API doğrulaması, veritabanı işlemleri, web arayüzü, ağ bağlantısı ve Linux servis yönetimi aşamalarını kapsar.

## 2. Test Ortamı

| Bileşen | Kullanılan Teknoloji |
|---|---|
| Donanım | Raspberry Pi 5 |
| İşletim sistemi | Raspberry Pi OS Lite |
| Veri kaynağı | Bash simülasyonu |
| Backend | FastAPI |
| Veritabanı | SQLite |
| Web arayüzü | HTML / CSS / JavaScript |
| Grafik | Chart.js |
| HTTP istemcisi | curl |

## 3. API Testleri

### TEST-API-01: Sağlık Kontrolü

İstek:

```bash
curl http://127.0.0.1:8000/api/health
```

Beklenen sonuç:

```json
{
  "status": "ok"
}
```

Amaç: API'nin istek kabul ettiğini doğrulamak.

### TEST-API-02: Geçerli Ölçüm Gönderme

İstek:

```bash
curl -X POST http://127.0.0.1:8000/api/readings \
-H "Content-Type: application/json" \
-d '{"temperature":24.7,"humidity":51.2}'
```

Beklenen sonuç:

- HTTP 201.
- Veritabanına yeni kayıt eklenmesi.
- API yanıtında kayıt ID'sinin dönmesi.

### TEST-API-03: Sıcaklık Alt Sınır Kontrolü

İstek:

```bash
curl -X POST http://127.0.0.1:8000/api/readings \
-H "Content-Type: application/json" \
-d '{"temperature":-41,"humidity":50}'
```

Beklenen sonuç:

HTTP 422.

### TEST-API-04: Sıcaklık Üst Sınır Kontrolü

İstek:

```bash
curl -X POST http://127.0.0.1:8000/api/readings \
-H "Content-Type: application/json" \
-d '{"temperature":100,"humidity":50}'
```

Beklenen sonuç:

HTTP 422.

### TEST-API-05: Nem Sınır Kontrolü

İstek:

```bash
curl -X POST http://127.0.0.1:8000/api/readings \
-H "Content-Type: application/json" \
-d '{"temperature":25,"humidity":101}'
```

Beklenen sonuç:

HTTP 422.

### TEST-API-06: Alarm Kontrolü

İstek:

```bash
curl -X POST http://127.0.0.1:8000/api/readings \
-H "Content-Type: application/json" \
-d '{"temperature":30,"humidity":50}'
```

Beklenen sonuç:

- HTTP 201.
- `is_alarm` değerinin `true` olması.

### TEST-API-07: Son Ölçümü Getirme

İstek:

```bash
curl http://127.0.0.1:8000/api/readings/latest
```

Beklenen sonuç:

En son kaydedilen ölçümün JSON formatında dönmesi.

### TEST-API-08: Ölçüm Geçmişi

İstek:

```bash
curl "http://127.0.0.1:8000/api/readings?limit=100"
```

Beklenen sonuç:

Son 100 ölçümün dönmesi.

### TEST-API-09: İstatistik Verileri

İstek:

```bash
curl "http://127.0.0.1:8000/api/stats?hours=24"
```

Beklenen sonuç:

Belirlenen zaman aralığı için kayıt sayısı, minimum, maksimum ve ortalama sıcaklık ile ortalama nem değerlerinin dönmesi.

## 4. Collector Testleri

### TEST-COLLECTOR-01: Simülasyon Verisi Üretimi

Komut:

```bash
./collector/collector.sh
```

Beklenen sonuç:

- Sıcaklık değeri üretilmesi.
- Nem değeri üretilmesi.
- Her 5 saniyede bir yeni ölçüm oluşturulması.

### TEST-COLLECTOR-02: Geçersiz Sıcaklık

Üretilen sıcaklık -40 °C altındaysa veya 85 °C üzerindeyse:

- Verinin API'ye gönderilmemesi.
- Terminale reddedilme mesajı yazılması.

### TEST-COLLECTOR-03: Geçerli Veri Gönderimi

Sıcaklık geçerli aralıktaysa:

- HTTP POST isteği gönderilmesi.
- HTTP 201 yanıtının kontrol edilmesi.
- Başarılı gönderim mesajının yazılması.

### TEST-COLLECTOR-04: API Bağlantısının Kesilmesi

Backend durdurulur ve collector çalışmaya devam eder.

Beklenen sonuç:

- Collector bağlantı hatasını yakalar.
- Hata mesajı üretir.
- Döngü sonraki ölçüm için çalışmaya devam eder.

Not: Mevcut collector başarısız verileri saklamaz ve otomatik tekrar göndermez.

## 5. Veritabanı Testleri

### TEST-DB-01: Tablo Oluşturma

API başlatıldığında `readings` tablosunun oluşturulması beklenir.

### TEST-DB-02: Kayıt Oluşturma

Geçerli ölçüm gönderildikten sonra yeni kaydın veritabanına eklenmesi beklenir.

### TEST-DB-03: Zaman Bilgisi

Yeni kayıtların `created_at` alanının otomatik oluşturulması beklenir.

### TEST-DB-04: Hata Durumunda İşlem Geri Alma

Veritabanı işlemi sırasında hata oluşursa transaction işleminin geri alınması beklenir.

## 6. Web Arayüzü Testleri

### TEST-WEB-01: Panelin Açılması

Tarayıcı üzerinden:

```text
http://RASPBERRY-PI-IP:8000/
```

Beklenen sonuç:

Web panelinin açılması.

### TEST-WEB-02: Güncel Ölçüm

Son sıcaklık ve nem değerlerinin kartlarda görüntülenmesi beklenir.

### TEST-WEB-03: Alarm Görünümü

Alarm durumunda alarm kartının görsel olarak değişmesi beklenir.

### TEST-WEB-04: Grafik Güncelleme

Son 100 ölçümün grafikte görüntülenmesi beklenir.

### TEST-WEB-05: Otomatik Güncelleme

Panelin her 5 saniyede bir API'den veri alması beklenir.

### TEST-WEB-06: İnternet Bağlantısının Kesilmesi

Chart.js CDN kaynağına erişilemediğinde grafik kütüphanesinin yüklenemeyebileceği doğrulanmalıdır.

Bu durum, ileride Chart.js dosyasının yerel olarak sunulması gereksinimini değerlendirmek için kullanılacaktır.

## 7. Ağ Testleri

### TEST-NET-01: API Port Kontrolü

```bash
sudo ss -ltnp
```

Beklenen sonuç:

Uvicorn sürecinin TCP 8000 portunu dinlemesi.

### TEST-NET-02: Yerel API Bağlantısı

```bash
curl http://127.0.0.1:8000/api/health
```

Beklenen sonuç:

API'nin yerel bağlantı üzerinden yanıt vermesi.

### TEST-NET-03: Yerel Ağ Erişimi

Başka bir cihazdan Raspberry Pi'nin IP adresi üzerinden API'ye erişilmesi beklenir.

## 8. Systemd Testleri

Bu testler servis dosyaları oluşturulduktan sonra uygulanacaktır.

| Test | Beklenen Sonuç |
|---|---|
| Raspberry Pi yeniden başlatılır | Servisler otomatik başlar. |
| API servisi durdurulur | API erişimi kesilir. |
| API servisi yeniden başlatılır | API tekrar çalışır. |
| Servis logları incelenir | Hata ve çalışma kayıtları görülür. |
| Collector servisi durdurulur | Yeni veri gönderimi durur. |

## 9. Test Sonuçlarının Kaydedilmesi

Test sonuçları aşağıdaki formatta kaydedilmelidir:

| Test ID | Test Tarihi | Sonuç | Açıklama |
|---|---|---|---|
| TEST-API-01 | - | Bekliyor | Sağlık kontrolü |
| TEST-API-02 | - | Bekliyor | Geçerli ölçüm |
| TEST-COLLECTOR-01 | - | Bekliyor | Simülasyon |
| TEST-WEB-01 | - | Bekliyor | Panel erişimi |

Testler gerçekleştirildikçe sonuçlar güncellenecektir.

## 10. Genel Test Hedefi

Sistemin yalnızca normal çalışma koşullarında değil, hatalı veri, bağlantı kesintisi ve servis problemleri gibi durumlarda da kontrollü davranması hedeflenmektedir.