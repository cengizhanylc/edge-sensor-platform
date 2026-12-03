
# Scripts – Linux Sistem Yönetimi Betikleri

## Amaç

Bu klasör, Raspberry Pi üzerinde çalışan sensör izleme sisteminin yönetimini kolaylaştıran Bash betiklerini içerir.

## Planlanan Betikler

| Betik | Görev |
|---|---|
| status.sh | Uygulama ve servis durumunu gösterir. |
| healthcheck.sh | API ve sistem sağlık kontrollerini yapar. |
| backup.sh | Veritabanı yedeklemesini yönetir. |

## Tasarım İlkeleri

- Hataları kontrollü şekilde yönetmek.
- Anlamlı log kayıtları oluşturmak.
- Tekrar çalıştırılabilir betikler hazırlamak.
- Dosya yollarını mümkün olduğunca dinamik belirlemek.
- Linux komutlarını amacına uygun kullanmak.

## Kullanılacak Linux Araçları

- Bash
- systemctl
- journalctl
- curl
- sqlite3
- flock

## Test

Her betik Raspberry Pi üzerinde ayrı ayrı test edilecek ve beklenmeyen durumlar kontrol edilecektir.

> Not: Planlanan betikler henüz geliştirilmemiştir.
