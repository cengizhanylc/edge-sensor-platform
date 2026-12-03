
# Web Paneli – Sensör İzleme Arayüzü

## 1. Modülün Amacı

Web paneli, Raspberry Pi üzerinde toplanan sıcaklık ve nem ölçümlerinin kullanıcı tarafından görüntülenmesini sağlar.

Arayüz üzerinden:

- Son sıcaklık ölçümü izlenir.
- Son nem ölçümü izlenir.
- Alarm durumu görüntülenir.
- Geçmiş ölçümler grafik üzerinde incelenir.
- Son 100 ölçüm takip edilir.

## 2. Kullanılan Teknolojiler

| Teknoloji | Kullanım |
|---|---|
| HTML5 | Sayfa yapısı |
| CSS3 | Görsel tasarım |
| JavaScript | API iletişimi ve dinamik güncelleme |
| Chart.js | Sensör verilerinin grafikle gösterilmesi |

## 3. Dosya Yapısı

```text
web/
├── index.html
├── style.css
├── chart.js
└── README.md
```

### index.html

Panelin HTML iskeletini oluşturur.

Sıcaklık, nem ve alarm kartlarını, grafik alanını ve gerekli JavaScript kaynaklarını içerir.

### style.css

Panelin görsel tasarımını, kartlarını ve alarm durumlarının stillerini yönetir.

### chart.js

Backend API ile iletişim kurar, ölçüm verilerini alır ve grafiği günceller.

## 4. API İletişimi

Frontend, aynı sunucu üzerinden aşağıdaki endpoint'leri kullanır:

| Endpoint | Kullanım |
|---|---|
| `/api/readings/latest` | Son ölçüm |
| `/api/readings?limit=100` | Son 100 ölçüm |

API adreslerinin göreli kullanılması sayesinde frontend aynı sunucuda çalışan API ile iletişim kurar.

Bu yaklaşım CORS yapılandırmasına ihtiyaç duyulmasını önler.

## 5. Grafik Sistemi

Chart.js kullanılarak iki ayrı veri serisi oluşturulur:

- Sıcaklık: Celsius (°C).
- Nem: Yüzde (%).

Grafikte iki ayrı Y ekseni kullanılır. Böylece farklı ölçü birimlerine sahip veriler birlikte görüntülenebilir.

## 6. Otomatik Güncelleme

Sayfa açıldığında ilk veri isteği gerçekleştirilir.

Ardından her 5 saniyede bir:

1. Son ölçüm alınır.
2. Ölçüm geçmişi alınır.
3. Sıcaklık ve nem kartları güncellenir.
4. Alarm durumu kontrol edilir.
5. Grafik yenilenir.

API yanıt vermediğinde hata JavaScript konsoluna yazılır.

## 7. Çalıştırma

Web paneli bağımsız bir sunucuya ihtiyaç duymaz.

FastAPI uygulaması tarafından statik dosya olarak sunulur.

Backend çalıştırıldıktan sonra:

`http://localhost:8000`

adresinden erişilebilir.

Raspberry Pi üzerinde aynı yerel ağdaki kullanıcılar Pi'nin ağ adresini kullanarak panele erişebilir.

## 8. İnternet Bağımlılığı

Mevcut sürümde Chart.js kütüphanesi jsDelivr CDN üzerinden yüklenmektedir.

Bu nedenle internet bağlantısı bulunmayan ağlarda grafik kütüphanesinin yüklenememesi mümkündür.

İlerleyen sürümde Chart.js yerel proje dosyası olarak sunulacaktır.

## 9. Güvenlik

Web paneli mevcut sürümde kimlik doğrulama içermez.

Yalnızca güvenilir yerel ağlarda kullanılmalıdır. Dış ağ erişimi sağlanmadan önce erişim kontrolü ve HTTPS gibi güvenlik önlemleri değerlendirilmelidir.
