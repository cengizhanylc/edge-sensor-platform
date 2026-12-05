# Kurulum ve Yapılandırma (Installation Guide)

## 1. Amaç

Bu belge, Edge Sensor Platform projesinin Raspberry Pi 5 üzerinde kurulması ve çalıştırılması için gerekli adımları açıklar.

Mevcut kurulum Raspberry Pi OS Lite (64-bit) işletim sistemi üzerinde gerçekleştirilmiştir.

## 2. Gereksinimler

### Donanım

- Raspberry Pi 5
- Raspberry Pi için uygun güç kaynağı
- MicroSD kart veya uygun depolama birimi
- Ağ bağlantısı
- Geliştirme için MacBook veya başka bir bilgisayar (isteğe bağlı)

### Yazılım

- Raspberry Pi OS Lite (64-bit)
- Python 3
- Python venv
- Git
- curl
- FastAPI
- Uvicorn
- Pydantic

## 3. İşletim Sistemi Hazırlığı

İşletim sistemi kurulduktan ve terminal erişimi sağlandıktan sonra paket listesi güncellenir:

```bash
sudo apt update
```

Gerekli sistem araçları kurulur:

```bash
sudo apt install -y git python3 python3-venv curl
```

Kurulumlar kontrol edilir:

```bash
python3 --version
git --version
curl --version
```

## 4. Projeyi İndirme

Proje GitHub üzerinden klonlanır:

```bash
mkdir -p ~/projects
cd ~/projects
git clone https://github.com/cengizhanylc/edge-sensor-platform.git
```

Proje klasörüne girilir:

```bash
cd ~/projects/edge-sensor-platform
```

Dosya yapısı kontrol edilir:

```bash
ls -la
```

## 5. Backend Ortamının Oluşturulması

Backend klasörüne geçilir:

```bash
cd backend
```

Python sanal ortamı oluşturulur:

```bash
python3 -m venv .venv
```

Sanal ortam etkinleştirilir:

```bash
source .venv/bin/activate
```

Bağımlılıklar yüklenir:

```bash
pip install -r requirements.txt
```

Sanal ortam etkinleştirildiğinde terminal başında `(.venv)` ifadesi görünür.

Not: Python sanal ortamı her cihazda ayrı oluşturulmalıdır. Bir bilgisayardaki `.venv` klasörü başka bir cihaza kopyalanmamalıdır.

## 6. Backend Uygulamasını Başlatma

Backend klasöründeyken:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

Parametrelerin anlamı:

- `uvicorn`: ASGI sunucusunu başlatır.
- `main`: `main.py` dosyasını belirtir.
- `app`: FastAPI uygulama nesnesini belirtir.
- `--host 0.0.0.0`: Uygulamanın tüm ağ arayüzlerinden bağlantı kabul etmesini sağlar.
- `--port 8000`: Uygulamanın 8000 portunda dinlemesini sağlar.

Uygulama başlatıldığında SQLite veritabanı ve gerekli tablo uygulamanın başlangıç aşamasında oluşturulur.

## 7. API Kontrolü

Sağlık kontrolü:

```bash
curl http://127.0.0.1:8000/api/health
```

Beklenen yanıt:

```json
{
  "status": "ok"
}
```

API dokümantasyonu:

```text
http://RASPBERRY-PI-IP:8000/docs
```

## 8. Collector Kurulumu ve Çalıştırılması

Yeni bir terminal oturumu açılır.

Proje klasörüne girilir:

```bash
cd ~/projects/edge-sensor-platform
```

Dosyanın çalıştırma izni kontrol edilir:

```bash
ls -l collector/collector.sh
```

Gerekirse çalıştırma izni verilir:

```bash
chmod +x collector/collector.sh
```

Collector başlatılır:

```bash
./collector/collector.sh
```

Collector her 5 saniyede bir simüle edilmiş veri üretir ve geçerli sıcaklık ölçümlerini API'ye gönderir.

Önemli: Backend çalışmıyorsa collector API'ye veri gönderemez.

## 9. Web Paneline Erişim

FastAPI uygulaması web dosyalarını statik olarak sunar.

Aynı Raspberry Pi üzerinde:

```text
http://127.0.0.1:8000/
```

Yerel ağdaki başka bir cihazdan:

```text
http://RASPBERRY-PI-IP:8000/
```

Panelde sıcaklık, nem, alarm durumu ve son 100 ölçümün grafiği görüntülenir.

Chart.js mevcut sürümde jsDelivr CDN üzerinden yüklendiğinden grafiklerin çalışması için internet bağlantısı gerekebilir.

## 10. Projeyi Durdurma

Uvicorn ve collector ayrı terminal süreçleri olarak çalıştırılıyorsa her birinin terminalinde:

```text
CTRL + C
```

kullanılarak durdurulabilir.

## 11. Kurulum Sonrası Kontrol Listesi

- [ ] Raspberry Pi OS Lite çalışıyor.
- [ ] Git kurulu.
- [ ] Python 3 kurulu.
- [ ] Proje GitHub üzerinden indirildi.
- [ ] Python sanal ortamı oluşturuldu.
- [ ] Python bağımlılıkları yüklendi.
- [ ] FastAPI başlatıldı.
- [ ] API sağlık kontrolü başarılı.
- [ ] Collector çalıştırıldı.
- [ ] SQLite veritabanına kayıt yapıldı.
- [ ] Web paneli açıldı.
- [ ] Grafikler görüntülendi.

## 12. Henüz Tamamlanmamış Kurulum Aşamaları

Aşağıdaki işlemler ilerleyen geliştirme aşamalarında tamamlanacaktır:

- systemd servislerinin kurulması.
- Backend ve collector servislerinin otomatik başlatılması.
- Fiziksel sensör entegrasyonu.
- Üretim ortamı yapılandırması.
- Güvenlik ve erişim kontrolünün geliştirilmesi.