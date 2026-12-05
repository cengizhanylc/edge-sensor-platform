# Veri Akışı (Data Flow)

## 1. Amaç

Bu belge, Edge Sensor Platform içerisinde sıcaklık ve nem ölçümlerinin veri kaynağından başlayarak veritabanına kaydedilmesine ve web arayüzünde görüntülenmesine kadar geçen süreci açıklar.

Mevcut sistemde veri kaynağı Bash ile oluşturulan simülasyon verileridir.

Fiziksel sensör entegrasyonu sonraki geliştirme aşamasında gerçekleştirilecektir.

## 2. Genel Veri Akışı

```text
+--------------------------+
|      Bash Collector      |
|                          |
|  Sıcaklık ve Nem Üretimi |
+------------+-------------+
             |
             v
+--------------------------+
|     Yerel Veri Kontrolü  |
|                          |
|  Sıcaklık: -40 / 85 °C   |
+------------+-------------+
             |
             | Geçerli veri
             v
+--------------------------+
|       HTTP POST          |
|       JSON Formatı       |
+------------+-------------+
             |
             v
+--------------------------+
|       FastAPI            |
|                          |
|    Pydantic Validation   |
+------------+-------------+
             |
             v
+--------------------------+
|      Alarm Kontrolü      |
|                          |
|     Temperature >= 30    |
+------------+-------------+
             |
             v
+--------------------------+
|         SQLite           |
|                          |
|      readings Table      |
+------------+-------------+
             |
             | HTTP GET
             v
+--------------------------+
|      Web Dashboard       |
|                          |
|   HTML / CSS / JavaScript|
|         Chart.js         |
+--------------------------+
```

## 3. Veri Üretimi

Mevcut uygulamada veri üretimi `collector/collector.sh` dosyasında gerçekleştirilmektedir.

Sıcaklık üretimi:

-100 ile +100 arasında rastgele tam sayı oluşturulur.

Nem üretimi:

0 ile 100 arasında rastgele tam sayı oluşturulur.

Veriler her 5 saniyede bir üretilir.

Örnek:

```text
Sicaklik=24 C
Nem=51 %
```

Bu değerler fiziksel sensörden okunmamaktadır. Test amacıyla üretilmektedir.

## 4. Collector İçerisinde Veri Kontrolü

Üretilen sıcaklık değeri API'ye gönderilmeden önce kontrol edilir.

Geçerli sıcaklık aralığı:

```text
-40 <= temperature <= 85
```

Sıcaklık bu aralığın dışındaysa veri gönderilmez.

Örnek:

```text
Üretilen veri: Sicaklik=95 C, Nem=45 %
VERİ REDDEDİLDİ: Sıcaklık izin verilen aralığın dışında.
```

Geçerli bir sıcaklık üretildiğinde veri gönderme aşamasına geçilir.

Nem değeri collector içerisinde ayrıca kontrol edilmemektedir. Ancak backend tarafında doğrulanmaktadır.

## 5. HTTP ve JSON İletişimi

Collector, verileri backend'e HTTP POST isteğiyle gönderir.

API adresi:

```text
http://127.0.0.1:8000/api/readings
```

Örnek JSON:

```json
{
  "temperature": 24,
  "humidity": 51
}
```

İstek içerisinde:

- HTTP metodu POST olarak kullanılır.
- İçerik türü application/json olarak belirtilir.
- Veriler JSON formatında gönderilir.
- curl komutu HTTP isteğini gerçekleştirir.

## 6. Backend Veri Doğrulama

FastAPI, gelen JSON verisini `ReadingIn` isimli Pydantic modeline göre doğrular.

Mevcut doğrulama sınırları:

| Alan | Minimum | Maksimum |
|---|---:|---:|
| temperature | -40.0 | 85.0 |
| humidity | 0.0 | 100.0 |

Bu sınırların dışındaki değerler HTTP 422 yanıtıyla reddedilir.

Örnek geçersiz istek:

```json
{
  "temperature": 100,
  "humidity": 50
}
```

Beklenen sonuç:

```text
HTTP 422 Unprocessable Entity
```

Bu kontrol, collector dışında API'ye başka bir istemci tarafından gönderilen hatalı verilerin de veritabanına kaydedilmesini engeller.

## 7. Alarm Kontrolü

Backend içerisinde sıcaklık alarm eşiği tanımlanmıştır.

```python
TEMP_ALARM_THRESHOLD = 30.0
```

Kontrol:

```python
is_alarm = data.temperature >= TEMP_ALARM_THRESHOLD
```

Örnek:

| Sıcaklık | Alarm |
|---:|---|
| 24 °C | Normal |
| 29 °C | Normal |
| 30 °C | Alarm |
| 35 °C | Alarm |

Alarm bilgisi veritabanına `is_alarm` alanında kaydedilir.

## 8. SQLite Veritabanına Kayıt

Veri doğrulandıktan ve alarm durumu hesaplandıktan sonra `db.insert_reading()` fonksiyonu çağrılır.

Veriler `readings` tablosuna kaydedilir.

Tablo alanları:

```sql
CREATE TABLE readings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    temperature REAL NOT NULL,
    humidity REAL NOT NULL,
    is_alarm INTEGER NOT NULL DEFAULT 0,
    created_at TEXT NOT NULL
);
```

Gerçek uygulamada `created_at` alanının varsayılan değeri SQLite tarafından oluşturulur:

```sql
datetime('now', 'localtime')
```

Kayıt işlemi sırasında:

- Sıcaklık değeri saklanır.
- Nem değeri saklanır.
- Alarm durumu saklanır.
- Kayıt zamanı oluşturulur.

SQLite bağlantısı işlem sonunda kapatılır. Hata oluşursa işlem geri alınır.

## 9. API Yanıtı

Veri başarıyla kaydedildiğinde API HTTP 201 yanıtı döndürür.

Örnek:

```json
{
  "id": 1,
  "temperature": 24.0,
  "humidity": 51.0,
  "is_alarm": false
}
```

Collector, HTTP yanıt kodunu kontrol eder.

- 201: Veri başarıyla kaydedildi.
- Diğer HTTP yanıtları: İstek başarısız olarak loglanır.
- Bağlantı hatası: API bağlantı hatası loglanır.

## 10. Web Arayüzünün Veri Alması

Web arayüzü JavaScript kullanarak API'den veri alır.

Kullanılan endpoint'ler:

| Endpoint | Görev |
|---|---|
| `/api/readings/latest` | Son ölçümü getirir. |
| `/api/readings?limit=100` | Son 100 ölçümü getirir. |

İlk veri isteği sayfa açıldığında yapılır.

Sonrasında her 5 saniyede bir veri yenileme işlemi tekrarlanır.

JavaScript:

1. Son ölçümü alır.
2. Ölçüm geçmişini alır.
3. Sıcaklık kartını günceller.
4. Nem kartını günceller.
5. Alarm durumunu günceller.
6. Chart.js grafiğini yeniler.

Sıcaklık ve nem değerleri grafikte ayrı veri serileri olarak gösterilir.

## 11. Hata Senaryoları

| Senaryo | Beklenen Davranış |
|---|---|
| Sıcaklık -40 °C altında | Collector veriyi göndermez. |
| Sıcaklık 85 °C üzerinde | Collector veriyi göndermez. |
| API'ye geçersiz sıcaklık gönderilmesi | HTTP 422 |
| API'ye geçersiz nem gönderilmesi | HTTP 422 |
| API bağlantısının kesilmesi | Collector hata logu oluşturur. |
| HTTP yanıtının 201 olmaması | Collector başarısızlık logu oluşturur. |
| Web API'ye ulaşamaması | JavaScript konsoluna hata yazılır. |

Mevcut collector başarısız gönderimlerde veriyi yerel kuyruğa kaydetmez ve otomatik tekrar gönderim mekanizması içermez.

## 12. Gelecekteki Fiziksel Veri Akışı

Fiziksel sensör entegrasyonu gerçekleştirildiğinde veri üretim aşaması değişecektir.

Hedeflenen yapı:

```text
+-------------------------+
|  Fiziksel Sensör        |
+------------+------------+
             |
             v
+-------------------------+
|  Gömülü Sistem          |
|  Örn. ESP32             |
+------------+------------+
             |
             v
+-------------------------+
|  Raspberry Pi Collector |
+------------+------------+
             |
             v
+-------------------------+
|  FastAPI                |
+------------+------------+
             |
             v
+-------------------------+
|  SQLite                 |
+------------+------------+
             |
             v
+-------------------------+
|  Web Dashboard          |
+-------------------------+
```

Gömülü sistem ile Raspberry Pi arasındaki haberleşme yöntemi donanım ve proje gereksinimlerine göre belirlenecektir.

Henüz UART, MQTT, TCP veya başka bir fiziksel haberleşme yöntemi kesinleştirilmemiştir.