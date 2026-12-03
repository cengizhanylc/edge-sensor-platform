
# Collector – Bash Sensör Veri Toplama

## Amaç

Bu modül, Raspberry Pi üzerinde sensörlerden sıcaklık ve nem ölçümlerinin Bash betikleri aracılığıyla alınmasından ve FastAPI backend sistemine gönderilmesinden sorumludur.

## Sorumluluklar

- Sensör veya simülasyon kaynağından ölçüm almak.
- Ölçüm değerlerini kontrol etmek.
- Verileri JSON formatına dönüştürmek.
- HTTP POST isteğiyle backend'e göndermek.
- Sensör ve ağ hatalarını yönetmek.
- Çalışma kayıtlarını oluşturmak.

## Veri Formatı

Backend tarafından kabul edilen JSON:

```json
{
  "temperature": 24.7,
  "humidity": 51.2
}
```

## API Bağlantısı

`POST /api/readings`

HTTP iletişimi için `curl` kullanılacaktır.

## Hata Senaryoları

- Sensör kaynağına erişilememesi.
- Boş veya geçersiz ölçüm alınması.
- API bağlantısının kesilmesi.
- HTTP isteğinin başarısız olması.

## Geliştirme Aşamaları

1. Simülasyon verisi üretimi.
2. Bash ile veri doğrulama.
3. API'ye veri gönderimi.
4. Fiziksel sensör entegrasyonu.
5. Hata ve yeniden deneme mekanizması.

## Linux Kazanımları

Bu modül Bash programlama, dosya okuma, süreç yönetimi, hata yakalama, HTTP iletişimi ve Linux üzerinde otomasyon konularını uygulamalı olarak ele alır.

> Not: Bu modül geliştirme aşamasındadır. Henüz tamamlanmamış özellikler uygulanmış kabul edilmemelidir.
