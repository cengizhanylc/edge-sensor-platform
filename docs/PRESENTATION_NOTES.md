# Proje Sunum Notları (Presentation Notes)

## 1. Projenin Tanıtımı

Edge Sensor Platform, Raspberry Pi 5 üzerinde geliştirilen Linux tabanlı bir sensör veri toplama ve izleme sistemidir.

Sistem, sıcaklık ve nem ölçümlerinin toplanmasını, doğrulanmasını, saklanmasını ve web arayüzünde görüntülenmesini sağlar.

Projenin mevcut sürümünde sensör verileri Bash ile simüle edilmektedir.

Fiziksel gömülü sistem entegrasyonu sonraki geliştirme aşamasıdır.

## 2. Projenin Amacı

Bu projenin amacı yalnızca bir web paneli oluşturmak değildir.

Asıl hedef, Linux üzerinde çalışan uçtan uca bir veri toplama sisteminin geliştirilmesidir.

Proje kapsamında:

- Linux işletim sistemi kullanımı.
- Bash programlama.
- Sensör verisi toplama mantığı.
- HTTP tabanlı haberleşme.
- REST API geliştirme.
- Veri doğrulama.
- SQLite veritabanı yönetimi.
- Web tabanlı veri görselleştirme.
- Linux servis yönetimi.

konuları uygulamalı olarak ele alınmaktadır.

## 3. Neden Raspberry Pi 5?

Raspberry Pi 5, Linux tabanlı uygulamaların gerçek donanım üzerinde geliştirilmesini sağlar.

Bu proje için tercih edilme nedenleri:

- Tam bir Linux işletim sistemi çalıştırabilmesi.
- Python ve Bash uygulamalarını çalıştırabilmesi.
- Ağ iletişimini desteklemesi.
- GPIO ve donanım arayüzleriyle genişletilebilmesi.
- Gömülü sistemlerle haberleşme için kullanılabilmesi.
- Düşük maliyetli bir geliştirme platformu olması.

## 4. Neden Raspberry Pi OS Lite?

Raspberry Pi OS Lite, masaüstü grafik arayüzü içermeyen daha hafif bir işletim sistemi sürümüdür.

Bu projede grafik arayüzüne ihtiyaç duyulmadığından terminal tabanlı çalışma tercih edilmiştir.

Bu yaklaşım Linux terminali, SSH, servis yönetimi ve ağ yapılandırması konularını doğrudan kullanmamızı sağlar.

## 5. Neden Bash?

Bash, Linux ortamında otomasyon ve sistem yönetimi için kullanılan bir kabuk betik dilidir.

Collector modülünde Bash kullanılarak:

- Simüle edilmiş ölçümler üretilir.
- Ölçüm sınırları kontrol edilir.
- HTTP istekleri gönderilir.
- Hata durumları yönetilir.
- Belirli aralıklarla veri toplama işlemi tekrarlanır.

Bash'in seçilme nedeni, veri toplama sürecinin Linux ortamında doğrudan çalışan bir betik üzerinden yönetilmesini sağlamaktır.

## 6. Neden FastAPI?

FastAPI, Python ile HTTP tabanlı API geliştirmek için kullanılmıştır.

Bu proje içerisinde:

- Gelen sensör verileri alınır.
- Veri doğrulaması yapılır.
- Alarm durumu hesaplanır.
- Veritabanına kayıt yapılır.
- Web arayüzüne ölçüm verileri sunulur.

FastAPI'nin otomatik API dokümantasyonu geliştirme ve test süreçlerini kolaylaştırır.

## 7. Neden SQLite?

SQLite, ayrı bir veritabanı sunucusu gerektirmeyen dosya tabanlı bir veritabanıdır.

Mevcut sistem tek bir Raspberry Pi üzerinde çalıştığından SQLite yeterli bir başlangıç çözümüdür.

Avantajları:

- Kurulum gereksinimi düşüktür.
- Python standart kütüphanesiyle kullanılabilir.
- Veriler yerel dosyada saklanır.
- Küçük ve orta ölçekli uygulamalarda kullanılabilir.

## 8. Neden Collector ve Backend Ayrı?

Collector ile backend'in ayrılması, veri kaynağı ile veri işleme katmanının birbirinden bağımsız olmasını sağlar.

Collector yalnızca ölçüm verisini elde eder ve API'ye gönderir.

Backend ise veriyi doğrular, alarm koşullarını değerlendirir ve veritabanına kaydeder.

Bu sayede gelecekte Bash simülasyonu fiziksel bir gömülü sistemle değiştirildiğinde backend'in temel yapısı korunabilir.

## 9. Neden HTTP ve JSON?

HTTP, farklı yazılım bileşenleri arasında haberleşme sağlar.

JSON ise ölçüm verilerinin yapılandırılmış şekilde taşınmasını sağlar.

Örnek:

```json
{
  "temperature": 24.7,
  "humidity": 51.2
}
```

Bu yapı hem Bash/curl hem Python hem de JavaScript tarafından kullanılabilir.

## 10. Neden systemd?

Bir Linux cihazında uygulamaların yalnızca terminal üzerinden başlatılması yeterli değildir.

Cihaz yeniden başlatıldığında uygulamaların otomatik çalışması ve arka planda yönetilmesi gerekir.

Systemd ile:

- Otomatik başlangıç.
- Servis durumu kontrolü.
- Yeniden başlatma politikaları.
- Log yönetimi.

sağlanması hedeflenmektedir.

## 11. Projenin Mevcut Yetenekleri

Mevcut sürümde:

- Raspberry Pi üzerinde Linux ortamı çalışmaktadır.
- FastAPI API sunmaktadır.
- SQLite ölçümleri saklamaktadır.
- Bash simülasyon verisi üretmektedir.
- Collector geçerli verileri API'ye göndermektedir.
- Web paneli ölçümleri görüntülemektedir.
- Alarm eşiği kontrol edilmektedir.

## 12. Henüz Gerçekleştirilmemiş Özellikler

Aşağıdaki özellikler henüz tamamlanmamıştır:

- Fiziksel sensörlerden veri alınması.
- Gömülü sistemle gerçek haberleşme.
- systemd servislerinin oluşturulması.
- Yönetim ve bakım betiklerinin tamamlanması.
- Otomatik veritabanı yedeklemesi.
- Gelişmiş hata yönetimi.
- Kimlik doğrulama ve HTTPS.

Sunum sırasında mevcut özelliklerle gelecek hedefleri birbirinden ayırmak önemlidir.

## 13. Linux Öğrenme Kazanımları

Proje aşağıdaki Linux konularını gerçek bir uygulama üzerinde kullanmayı amaçlamaktadır:

| Konu | Projedeki Kullanımı |
|---|---|
| Dosya sistemi | Proje klasör yapısı |
| Bash | Veri toplama betiği |
| Dosya izinleri | Betik çalıştırma izinleri |
| Python venv | Bağımlılık izolasyonu |
| Süreç yönetimi | Uvicorn ve collector süreçleri |
| Ağ yönetimi | Ethernet, IP ve port kontrolü |
| HTTP | API haberleşmesi |
| systemd | Servis yönetimi |
| journalctl | Servis logları |
| Git | Versiyon kontrolü |

## 14. Gelecek Geliştirme Hedefleri

- Fiziksel sensör entegrasyonu.
- ESP32 veya başka bir gömülü sistemle haberleşme.
- Veri kaynağı bağlantı hatalarının yönetilmesi.
- Systemd servislerinin kurulması.
- Log ve yedekleme mekanizmalarının geliştirilmesi.
- Güvenlik iyileştirmeleri.
- Daha kapsamlı test senaryoları.

## 15. Projenin Genel Değerlendirmesi

Edge Sensor Platform, Linux tabanlı bir cihaz üzerinde sensör verisi toplama ve izleme sisteminin temel bileşenlerini bir araya getirmektedir.

Proje; Linux işletim sistemi, Bash, Python, API, veritabanı ve web teknolojilerinin birlikte kullanılmasını göstermektedir.

Gelecekte fiziksel gömülü sistem entegrasyonuyla gerçek sensör verileri üzerinde çalışabilecek şekilde genişletilmesi hedeflenmektedir.