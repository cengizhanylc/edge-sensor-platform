# Linux İşletim ve Sistem Yönetimi (Linux Operations)

## 1. Amaç

Bu belge, Edge Sensor Platform projesinin Raspberry Pi OS Lite üzerinde yönetilmesi sırasında kullanılan Linux komutlarını ve sistem yönetimi işlemlerini açıklar.

Proje kapsamında Linux terminali üzerinden dosya yönetimi, süreç yönetimi, ağ kontrolü, servis yönetimi, log inceleme ve Bash otomasyonu gerçekleştirilmektedir.

## 2. Linux Dosya Sistemi

Projenin geliştirme ortamındaki konumu:

```text
/home/cengizhan/projects/edge-sensor-platform
```

Bu dizin kullanıcının home dizini altında bulunan proje klasörüdür.

Önemli Linux dizinleri:

| Dizin | Görevi |
|---|---|
| `/home` | Kullanıcı dizinleri |
| `/etc` | Sistem yapılandırma dosyaları |
| `/var` | Değişken sistem verileri ve loglar |
| `/var/log` | Sistem ve uygulama logları |
| `/opt` | Ek uygulama yazılımları |
| `/usr/bin` | Kullanıcı komutları |
| `/tmp` | Geçici dosyalar |

Mevcut proje geliştirme ortamında `/home/cengizhan/projects/` altında tutulmaktadır.

## 3. Temel Dosya ve Dizin Komutları

Mevcut dizini görüntüleme:

```bash
pwd
```

Dizin içeriğini listeleme:

```bash
ls -la
```

Dizin değiştirme:

```bash
cd ~/projects/edge-sensor-platform
```

Dizin oluşturma:

```bash
mkdir -p yeni-dizin
```

Dosya kopyalama:

```bash
cp kaynak.txt hedef.txt
```

Dosya taşıma veya yeniden adlandırma:

```bash
mv eski.txt yeni.txt
```

Dosya silme:

```bash
rm dosya.txt
```

## 4. Linux Dosya İzinleri

Linux üzerinde her dosyanın erişim izinleri bulunur.

Üç temel izin:

| İzin | Anlamı |
|---|---|
| r | Read – Okuma |
| w | Write – Yazma |
| x | Execute – Çalıştırma |

Dosya izinlerini görüntüleme:

```bash
ls -l collector/collector.sh
```

Çalıştırma izni verme:

```bash
chmod +x collector/collector.sh
```

İzinleri sayısal olarak belirleme:

```bash
chmod 755 collector/collector.sh
```

Bu örnekte dosya sahibi okuma, yazma ve çalıştırma; diğer kullanıcılar okuma ve çalıştırma iznine sahiptir.

## 5. Kullanıcı ve Yetki Yönetimi

Mevcut kullanıcı:

```bash
whoami
```

Kullanıcı ve grup bilgileri:

```bash
id
```

Yönetici yetkisi gerektiren işlemlerde:

```bash
sudo komut
```

kullanılır.

Güvenlik açısından uygulamaların gereksiz yere root kullanıcısıyla çalıştırılmaması hedeflenmektedir.

## 6. Python Sanal Ortamı

Backend bağımlılıkları proje için oluşturulan sanal ortamda tutulur.

Sanal ortam oluşturma:

```bash
python3 -m venv .venv
```

Etkinleştirme:

```bash
source .venv/bin/activate
```

Devre dışı bırakma:

```bash
deactivate
```

Kurulu paketleri görüntüleme:

```bash
pip list
```

Sanal ortamın kullanılmasının amacı, sistem Python paketleriyle proje bağımlılıklarının birbirine karışmasını önlemektir.

## 7. Bash Betiklerinin Yönetimi

Collector Bash ile geliştirilmiştir.

Betik sözdizimini kontrol etme:

```bash
bash -n collector/collector.sh
```

Çalıştırma izni verme:

```bash
chmod +x collector/collector.sh
```

Çalıştırma:

```bash
./collector/collector.sh
```

Bash hata yönetiminde kullanılan ayar:

```bash
set -euo pipefail
```

Bu ayar:

- `-e`: Hata durumlarında betiğin beklenmedik şekilde devam etmesini önlemeye yardımcı olur.
- `-u`: Tanımlanmamış değişken kullanımını hata kabul eder.
- `pipefail`: Pipe zincirindeki başarısız komutların durumunun yakalanmasını sağlar.

## 8. Süreç Yönetimi (Process Management)

Çalışan süreçleri listeleme:

```bash
ps aux
```

Uvicorn sürecini arama:

```bash
pgrep -af uvicorn
```

Port kullanımını kontrol etme:

```bash
sudo ss -ltnp
```

Bir süreci sonlandırma:

```bash
kill PID
```

Buradaki PID, ilgili sürecin işlem numarasıdır.

Öncelikle uygulamanın kendi terminalinde CTRL+C kullanılarak kontrollü şekilde durdurulması tercih edilmelidir.

## 9. Ağ Yönetimi

Ağ arayüzlerini görüntüleme:

```bash
ip addr
```

IPv4 adreslerini görüntüleme:

```bash
ip -4 addr
```

Yönlendirme tablosunu görüntüleme:

```bash
ip route
```

Ağ cihazlarının durumunu görüntüleme:

```bash
nmcli device status
```

Belirli bir ağ cihazının ayrıntılarını görüntüleme:

```bash
nmcli device show eth0
```

İnternet bağlantısını test etme:

```bash
ping -c 4 1.1.1.1
```

DNS çözümlemesini test etme:

```bash
ping -c 4 github.com
```

API'nin yerel bağlantısını test etme:

```bash
curl http://127.0.0.1:8000/api/health
```

## 10. Systemd Servis Yönetimi

Systemd servisleri oluşturulduktan sonra aşağıdaki komutlar kullanılacaktır.

Servis başlatma:

```bash
sudo systemctl start sensor-api
```

Servis durdurma:

```bash
sudo systemctl stop sensor-api
```

Servis durumunu görüntüleme:

```bash
sudo systemctl status sensor-api
```

Açılışta otomatik başlatma:

```bash
sudo systemctl enable sensor-api
```

Otomatik başlatmayı kaldırma:

```bash
sudo systemctl disable sensor-api
```

Servisleri yeniden başlatma:

```bash
sudo systemctl restart sensor-api
```

Not: Bu komutlar ilgili service dosyaları oluşturulup sisteme tanıtıldıktan sonra kullanılacaktır.

## 11. Log Yönetimi

Linux servislerinin logları journalctl üzerinden incelenebilir.

Servis loglarını görüntüleme:

```bash
journalctl -u sensor-api
```

Canlı log takibi:

```bash
journalctl -u sensor-api -f
```

Son kayıtları görüntüleme:

```bash
journalctl -u sensor-api -n 50
```

Log yönetimi, bağlantı hatalarının ve uygulama sorunlarının tespit edilmesi için kullanılacaktır.

## 12. Git ve Versiyon Kontrolü

Çalışma dizinindeki değişiklikleri görüntüleme:

```bash
git status
```

Değişiklikleri ekleme:

```bash
git add .
```

Commit oluşturma:

```bash
git commit -m "Update project documentation"
```

GitHub'a gönderme:

```bash
git push origin main
```

Uzak depodaki değişiklikleri alma:

```bash
git pull origin main
```

Git, proje geliştirme sürecindeki değişikliklerin takip edilmesini sağlar.

## 13. Linux Yönetiminde Hedeflenen Kazanımlar

Bu proje aracılığıyla aşağıdaki Linux konularının uygulamalı olarak öğrenilmesi hedeflenmektedir:

- Linux dosya sistemi.
- Kullanıcı ve grup yönetimi.
- Dosya izinleri.
- Bash programlama.
- Süreç yönetimi.
- Python sanal ortamları.
- Ağ yapılandırması.
- HTTP iletişimi.
- systemd servis yönetimi.
- journalctl ile log inceleme.
- Git ve GitHub kullanımı.