# Görüntü İşleme Laboratuvarı - Modüler Karşılaştırma Aracı

Bu proje, temel ve ileri seviye görüntü işleme algoritmalarının hem **OpenCV** kütüphanesi kullanılarak hem de **manuel (sıfırdan matris/matematiksel işlemler)** olarak nasıl uygulandığını yan yana gösteren, kullanıcı dostu bir arayüze (GUI) sahip bir masaüstü uygulamasıdır.

Uygulama, algoritmaların arka planındaki matematiği anlamak, işlem sürelerini ve çıktılarını kıyaslamak amacıyla modüler bir yapıda tasarlanmıştır.

<img width="1916" height="1013" alt="Ekran görüntüsü 2026-07-23 163917" src="https://github.com/user-attachments/assets/05f78e35-202e-4b74-af27-73fbf8967f8b" />
<img width="1917" height="1016" alt="Ekran görüntüsü 2026-07-23 163928" src="https://github.com/user-attachments/assets/c9b46a5d-5d62-43d2-b138-46ce55610bfb" />

## 🚀 Özellikler

- **Modern ve Karanlık Tema:** `customtkinter` ile geliştirilmiş şık ve akıcı kullanıcı arayüzü.
- **Kıyaslamalı Analiz:** Yüklenen orijinal görüntüyü, OpenCV çıktısını ve Manuel hesaplama çıktısını aynı anda görüntüleme.
- **Anlık Kod Görüntüleme:** Arayüz üzerinden seçilen algoritmanın hem OpenCV hem de Manuel kod yapısını arayüz içerisindeki sekmelerden anlık olarak okuyabilme.
- **Geniş Algoritma Kütüphanesi:** 29 farklı görüntü işleme ve morfolojik işlem.
- **Modüler Mimari:** Her bir algoritmanın ayrı bir `.py` dosyasında (Kapsülleme) tutulduğu temiz ve sürdürülebilir kod dizilimi.

## 🧮 Desteklenen İşlemler

Arayüz üzerinden uygulanabilen işlemler şunlardır:
- **Temel Dönüşümler:** Griye Çevirme, Negatif, Parlaklık/Kontrast, Logaritmik ve Gamma (Power-Law) Dönüşümü.
- **Histogram İşlemleri:** Histogram Çıkarımı, Kontrast Germe (Stretching), Histogram Eşitleme.
- **Filtreler:** Mean (Ortalama), Gaussian ve Median Filtreleri.
- **Kenar Bulma ve Keskinleştirme:** Laplacian, Keskinleştirme, Sobel (X, Y) ve Prewitt (X, Y).
- **Geometrik İşlemler:** Aynalama, Ters Çevirme, Zoom In/Out, Döndürme (90°, 270°).
- **Morfolojik İşlemler:** Aşındırma (Erosion), Yayma (Dilation), Açma (Opening), Kapama (Closing) ve Smoothing.

## 📂 Proje Yapısı

```text
├── algorithms/                 # Tüm algoritmaların modüler olarak tutulduğu dizin
│   ├── contrast_brightness.py
│   ├── gaussian_filter.py
│   ├── sobel.py
│   ├── ... (diğer algoritmalar)
│   └── __init__.py
├── main.py                     # Arayüz (GUI) ve ana uygulama döngüsü
├── README.md                   # Proje dokümantasyonu<img width="1916" height="1013" alt="Ekran görüntüsü 2026-07-23 163917" src="https://github.com/user-attachments/assets/3a885499-96d8-4036-829a-fc78a3c668c1" />
<img width="1917" height="1016" alt="Ekran görüntüsü 2026-07-23 163928" src="https://github.com/user-attachments/assets/2d0b4ab4-0caa-4392-9074-fea285d5bb3c" />
<img width="1916" height="1013" alt="Ekran görüntüsü 2026-07-23 163917" src="https://github.com/user-attachments/assets/5145a3db-0399-41e4-840e-aaffaacf1ddc" />
<img width="1917" height="1016" alt="Ekran görüntüsü 2026-07-23 163928" src="https://github.com/user-attachments/assets/59738fbd-227f-4bc5-b942-8cc12be14f08" />
<img width="1917" height="1016" alt="Ekran görüntüsü 2026-07-23 163928" src="https://github.com/user-attachments/assets/46b60cfe-8b87-43d8-8562-ddc35a05a971" />
<img width="1916" height="1013" alt="Ekran görüntüsü 2026-07-23 163917" src="https://github.com/user-attachments/assets/2c919384-9e98-407e-af99-94e4d88d1d59" />
