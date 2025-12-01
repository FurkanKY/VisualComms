# VisualComms: QPSK Modulation & AWGN Channel Simulator

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Status](https://img.shields.io/badge/Status-Educational-orange)

## Proje Hakkında
Bu proje, dijital haberleşme sistemlerinin temel yapı taşlarını simüle eden Python tabanlı bir araçtır. QPSK (Quadrature Phase Shift Keying) modülasyonunu ve AWGN kanal modelini kullanarak, farklı gürültü seviyelerinde sistemin Bit Hata Oranı (BER) performansını analiz eder.


## Özellikler
* **Rastgele Bit Üretimi:** Dinamik veri kaynağı simülasyonu.
* **QPSK Modülatörü:** Bitlerin karmaşık düzlemde (I/Q) sembollere dönüştürülmesi.
* **Gürültü Simülasyonu:** Ayarlanabilir SNR (Signal-to-Noise Ratio) değeri.
* **Görselleştirme:** Gerçek zamanlı Constellation Diagram (Yıldız Kümesi) çizimi.

## 📊 Örnek Çıktılar

### 1. Yüksek Gürültü (Low SNR: 5 dB)
Gürültü seviyesi yüksekken semboller dağılır ve hata oranı artar.
![Low SNR Grafiği](assets/snr_low.png)

### 2. Düşük Gürültü (High SNR: 20 dB)
İdeal iletişime yakın, net karar bölgeleri oluşur.
![High SNR Grafiği](assets/snr_high.png)

## 🚀 Nasıl Çalıştırılır?

1. Kütüphaneleri yükleyin:
   ```bash
   pip install numpy matplotlib
2. Simülasyonu başlatın:
   python src/main.py