#   Atomic Harvest: Engineer Edition

> **"Operasyonel nükleer reaksiyon kontrolü ve kriz yönetimi simülasyonu."**

Atomic Harvest, nükleer enerji santrallerinin teknik yönetimini konu alan, mühendislik odaklı bir simülasyondur. Bu sürüm, Python/Pygame tabanlı çok modüllü bir mimariye ve standalone çalıştırılabilir bir dosyaya (.exe) sahiptir.

---

##   Öne Çıkan Mühendislik Özellikleri

* **Çok Modüllü Mimari:** `reactor_logic.py`, `entities.py` ve `interaction.py` ile ayrılmış, temiz ve sürdürülebilir kod yapısı.
* **Gerçekçi Telemetri:** Reaktör verilerini izlemek için özel osiloskop görselleştirmeleri.
* **Kritik Basınç Yönetimi:** 180 BAR sınırında $PV=nRT$ prensiplerine dayalı risk simülasyonu.
* **Hızlı Başlatma:** `Baslat.bat` dosyası ile tek tıkla simülasyon başlatma imkanı.

---

##   Kurulum ve Çalıştırma

### Seçenek 1: Standalone (.exe) - Tavsiye Edilen
Herhangi bir Python kurulumuna gerek duymadan, `dist/` klasörü altındaki `AtomicHarvest.exe` dosyasını çalıştırarak doğrudan simülasyona başlayabilirsiniz.

### Seçenek 2: Kaynak Koddan Çalıştırma
Gerekli kütüphaneleri yükledikten sonra ana terminalden projeyi başlatın:
```bash
python main.py