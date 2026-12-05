# Sistem Mimarisi (System Architecture)

## 1. Proje Hakkında

Edge Sensor Platform, Raspberry Pi 5 üzerinde geliştirilen Linux tabanlı bir sensör veri toplama ve izleme sistemidir.

Projenin temel amacı; sıcaklık ve nem ölçümlerinin toplanması, doğrulanması, veritabanında saklanması ve web arayüzü üzerinden izlenmesidir.

Sistem şu anda Bash ile üretilen simüle edilmiş sensör verileriyle çalışmaktadır. Fiziksel bir gömülü sistemden veri alınması, sonraki geliştirme aşamalarında gerçekleştirilecektir.

Proje kapsamında Linux işletim sistemi yönetimi, Bash programlama, Python tabanlı API geliştirme, veritabanı yönetimi, HTTP haberleşmesi ve sistem servislerinin yönetimi uygulamalı olarak ele alınmaktadır.

## 2. Mimari Yaklaşım

Proje, modüler mimari (Modular Architecture) yaklaşımıyla tasarlanmıştır.

Her bileşen belirli bir sorumluluğa sahiptir. Veri toplama, işleme, saklama, sunma ve sistem yönetimi işlemleri birbirinden ayrılmıştır.

Bu yaklaşımın temel amacı, bir bileşenin değiştirilmesinin diğer bileşenlerde gereksiz değişikliklere neden olmasını önlemektir.

Örneğin gelecekte simüle edilmiş veri kaynağı fiziksel bir ESP32 veya başka bir gömülü sistemle değiştirildiğinde, FastAPI ve web arayüzünün temel yapısının korunması hedeflenmektedir.

## 3. Genel Sistem Mimarisi

Mevcut veri akışı:

```text
             Raspberry Pi 5
          Raspberry Pi OS Lite
                    |
                    v
          Bash Sensor Collector
          (Simulated Sensor Data)
                    |
                    | HTTP POST / JSON
                    v
              FastAPI Backend
                    |
              Pydantic Validation
                    |
              Alarm Threshold
                    |
                    v
                SQLite
                    |
                    | HTTP GET / JSON
                    v
             Web Dashboard
                    |
                    v
              Web Browser
```

Sistem yönetimi:

```text
        Linux Operating System
                  |
          +-------+-------+
          |               |
        systemd         scripts
          |               |
     Application      Administration
      Services        and Maintenance
```

## 4. Sistem Bileşenleri

### 4.1. İşletim Sistemi

Donanım: Raspberry Pi 5

İşletim sistemi: Raspberry Pi OS Lite (64-bit)

Raspberry Pi, uygulamanın çalıştığı ana platformdur.

Linux üzerinde aşağıdaki işlemler gerçekleştirilmektedir:

- Uygulama süreçlerinin çalıştırılması.
- Dosya ve dizin yönetimi.
- Python sanal ortamının yönetilmesi.
- Ağ bağlantılarının yönetilmesi.
- Bash betiklerinin çalıştırılması.
- İlerleyen aşamada systemd servislerinin yönetilmesi.

### 4.2. Veri Toplama Katmanı (Collector)

Konum: `collector/`

Collector, sensör verilerinin elde edilmesi ve backend sistemine iletilmesinden sorumludur.

Mevcut uygulamada veri üretimi Bash kullanılarak simüle edilmektedir.

Mevcut özellikler:

- -100 ile +100 arasında rastgele sıcaklık değeri üretir.
- 0 ile 100 arasında rastgele nem değeri üretir.
- Sıcaklık değerinin izin verilen aralıkta olup olmadığını kontrol eder.
- Geçerli sıcaklık değerlerini JSON formatında API'ye gönderir.
- HTTP yanıt kodunu kontrol eder.
- Her 5 saniyede bir veri üretme ve gönderme işlemini tekrarlar.
- Hata ve çalışma bilgilerini terminale yazar.

Sıcaklık için kullanılan geçerli aralık -40 °C ile 85 °C arasındadır.

Fiziksel sensör entegrasyonu henüz gerçekleştirilmemiştir.

### 4.3. Backend Katmanı

Konum: `backend/`

Backend, Python programlama dili ve FastAPI kullanılarak geliştirilmiştir.

Uygulama Uvicorn ASGI sunucusu üzerinden çalıştırılmaktadır.

Temel sorumlulukları:

- HTTP isteklerini karşılamak.
- Gelen sensör verilerini doğrulamak.
- Sıcaklık alarm koşulunu değerlendirmek.
- Verileri SQLite veritabanına kaydetmek.
- Son ölçümü ve geçmiş ölçümleri sunmak.
- Ölçüm istatistiklerini hesaplamak.
- Web arayüzünün statik dosyalarını sunmak.

Pydantic, API'ye gönderilen verilerin belirlenen sınırlar içerisinde olup olmadığını kontrol etmek için kullanılmaktadır.

### 4.4. Veritabanı Katmanı

Teknoloji: SQLite

Veritabanı, sensör ölçümlerinin kalıcı olarak saklanmasını sağlar.

Mevcut `readings` tablosu aşağıdaki alanlardan oluşur:

| Alan | Açıklama |
|---|---|
| id | Benzersiz kayıt numarası |
| temperature | Sıcaklık ölçümü |
| humidity | Nem ölçümü |
| is_alarm | Alarm durumu |
| created_at | Kayıt zamanı |

SQLite tercih edilmesinin nedeni, mevcut uygulamanın tek bir Raspberry Pi üzerinde çalışması ve ayrı bir veritabanı sunucusuna ihtiyaç duymamasıdır.

Veritabanı bağlantısı ve SQL işlemleri `backend/db.py` içerisinde yönetilmektedir.

### 4.5. Web Arayüzü

Konum: `web/`

Web arayüzü HTML, CSS ve JavaScript kullanılarak geliştirilmiştir.

Chart.js, ölçümlerin grafik üzerinde gösterilmesi için kullanılmaktadır.

Arayüzün özellikleri:

- Anlık sıcaklık değerini gösterme.
- Anlık nem değerini gösterme.
- Alarm durumunu gösterme.
- Son güncelleme zamanını gösterme.
- Son 100 ölçümü grafik üzerinde görüntüleme.
- API'den 5 saniyede bir yeni veri alma.

Web arayüzü FastAPI tarafından statik dosya olarak sunulmaktadır.

### 4.6. Yönetim Betikleri (Scripts)

Konum: `scripts/`

Bu klasör, uygulamanın yönetimi ve bakım işlemlerini kolaylaştırmak amacıyla oluşturulmuştur.

Planlanan özellikler:

- Servis durumunu kontrol etme.
- API sağlık kontrolü gerçekleştirme.
- Veritabanı yedekleme.
- Tekrarlanan yönetim işlemlerini otomatikleştirme.

Yönetim betikleri henüz tamamlanmamıştır.

### 4.7. Servis Yönetimi (Systemd)

Konum: `systemd/`

Systemd, uygulamaların Linux üzerinde servis olarak çalıştırılmasını sağlayacaktır.

Planlanan servisler:

- `sensor-api.service`
- `sensor-collector.service`

Hedeflenen özellikler:

- Sistem açılışında otomatik başlatma.
- Uygulamaları arka planda çalıştırma.
- Servis durumlarını takip etme.
- Hata durumunda yeniden başlatma politikaları uygulama.
- Log kayıtlarını journalctl üzerinden inceleme.

Servis tanımları henüz tamamlanmamıştır.

## 5. Kullanılan Teknolojiler

| Teknoloji | Kullanım Amacı |
|---|---|
| Raspberry Pi 5 | Ana donanım platformu |
| Raspberry Pi OS Lite | Linux işletim sistemi |
| Bash | Veri toplama ve otomasyon |
| curl | HTTP istekleri |
| Python | Backend geliştirme |
| FastAPI | REST API |
| Uvicorn | ASGI sunucusu |
| Pydantic | Veri doğrulama |
| SQLite | Veri saklama |
| HTML | Web sayfa yapısı |
| CSS | Arayüz tasarımı |
| JavaScript | API iletişimi ve dinamik güncelleme |
| Chart.js | Grafik oluşturma |
| Git | Versiyon kontrolü |
| GitHub | Kaynak kod yönetimi |
| systemd | Linux servis yönetimi |

## 6. Haberleşme Yapısı

| Kaynak | Hedef | Protokol / Yöntem |
|---|---|---|
| Collector | Backend | HTTP POST / JSON |
| Web Dashboard | Backend | HTTP GET / JSON |
| Backend | SQLite | SQLite işlemleri |
| systemd | Uygulama süreçleri | Linux servis yönetimi |

Backend varsayılan olarak TCP 8000 portunda çalışmaktadır.

Collector, aynı Raspberry Pi üzerinde çalışan API'ye `127.0.0.1` adresi üzerinden erişmektedir.

Web arayüzü ise göreli API adresleri kullanarak aynı sunucu üzerinden veri almaktadır.

## 7. Mimari Tasarım İlkeleri

### Sorumlulukların Ayrılması (Separation of Concerns)

Her bileşen belirli bir görevi yerine getirir. Veri toplama, veri doğrulama, saklama ve görselleştirme işlemleri birbirinden ayrılmıştır.

### Modülerlik (Modularity)

Bileşenler ayrı ayrı geliştirilebilir ve test edilebilir.

### Gevşek Bağımlılık (Loose Coupling)

Collector, veritabanına doğrudan erişmez. Backend ile HTTP API üzerinden haberleşir.

### Genişletilebilirlik (Extensibility)

Simülasyon veri kaynağının fiziksel sensör veya gömülü sistemle değiştirilmesi hedeflenmektedir.

### Sürdürülebilirlik (Maintainability)

Düzenli dosya yapısı, ayrı modüller ve teknik dokümantasyon sayesinde sistemin bakımının kolaylaştırılması amaçlanmaktadır.

## 8. Mevcut Geliştirme Durumu

| Bileşen | Durum |
|---|---|
| Raspberry Pi 5 ortamı | Kuruldu |
| FastAPI backend | Çalışıyor |
| SQLite veri saklama | Çalışıyor |
| Web Dashboard | Çalışıyor |
| Bash veri simülasyonu | Çalışıyor |
| Simüle edilen verinin API'ye gönderilmesi | Çalışıyor |
| Fiziksel sensör entegrasyonu | Henüz yapılmadı |
| Systemd servisleri | Planlandı |
| Yönetim betikleri | Planlandı |
| Kapsamlı hata testleri | Planlandı |

## 9. Gelecek Geliştirmeler

- Fiziksel gömülü sistemden sensör verisi alma.
- Gerçek sensör verilerinin API'ye aktarılması.
- Veri kaynağı bağlantı hatalarının yönetilmesi.
- Systemd servislerinin oluşturulması.
- Otomatik başlatma ve yeniden başlatma mekanizmaları.
- Log yönetiminin geliştirilmesi.
- Veritabanı yedekleme mekanizması.
- Ağ ve güvenlik yapılandırmasının iyileştirilmesi.
- Sistem testlerinin genişletilmesi.