
# systemd – Linux Servis Yönetimi

## Amaç

Bu modül, sensör veri toplama uygulamasının Raspberry Pi açıldığında otomatik başlatılmasını ve Linux servisleri üzerinden yönetilmesini kapsar.

## systemd Nedir?

systemd, Linux sistemlerinde servisleri ve sistem başlangıç süreçlerini yöneten bir sistem ve servis yöneticisidir.

## Planlanan Servisler

| Servis | Görev |
|---|---|
| sensor-api.service | FastAPI uygulamasını başlatır. |
| sensor-collector.service | Bash sensör toplama betiğini başlatır. |

## Temel Yönetim Komutları

```bash
sudo systemctl start sensor-api
sudo systemctl stop sensor-api
sudo systemctl status sensor-api
sudo systemctl enable sensor-api
```

## Log Yönetimi

```bash
journalctl -u sensor-api
journalctl -u sensor-collector -f
```

## Otomatik Başlangıç

Servisler gerekli yapılandırmalar yapıldıktan sonra `multi-user.target` üzerinden sistem başlangıcına dahil edilecektir.

## Test Senaryoları

- Raspberry Pi yeniden başlatıldığında servislerin başlaması.
- Servisin beklenmedik şekilde kapanması.
- Servisin yeniden başlatılması.
- Servis loglarının incelenmesi.

> Not: Servis dosyaları henüz oluşturulmamıştır. Bu belge hedeflenen yapıyı açıklar.
