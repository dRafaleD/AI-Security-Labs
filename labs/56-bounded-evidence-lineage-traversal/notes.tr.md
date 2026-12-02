# Gün 56 — Sınırlı Kanıt Soyu Gezintisi

## Kavram

Atıf köklerini izlemek için özyineleme yerine açık DFS yığını kullan. Ortak ata döngü sanılmasın diye etkin atalar ve tamamlanmış düğümleri ayır. Ziyaret bütçesi benzersiz düğümleri sınırlar; üretimde kenar, bayt ve süre sınırı da gerekir. Kök kimliği tek başına doğruluğu kanıtlamaz.

## Çözümlü örnek

c, a ve b'ye; b, a'ya atıf yapıyor. Bütçe 3 ise tek kök a; bütçe 2 ise çekimser sonuç. Bütçe hatasında kısmi kök döndürülmez.

## Yerel uygulama

[Kodu](lab.py) oku, sonucu tahmin et ve testleri çalıştır.

```sh
python -m unittest -v test_lab.py
```

[Testleri](test_lab.py) incele; bir sınır değerini değiştir ve beklenen sonucu kaydet.

## Mini görev

Ayrı kenar sayısı sınırı ekle ve çok sayıda yinelenen atıf içeren düğümü test et. Döngü ve bütçe aşımı ayrımını koru.

## Tekrar

- Sonucun varsayımları neler?
- Hangi durumda çekimser kalınmalı?
- Üretim ortamında hangi ek kontrol gerekli?

Yalnızca sentetik yerel veriler kullan.

[English](notes.md)
