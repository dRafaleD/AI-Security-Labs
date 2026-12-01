# Gün 55 — Kanıt Soyunda Döngü Tespiti

## Kavram

Küçük sentetik grafikte kaynak köklerini çözümle. Ortak atalar bağımsız kaynak sayılmaz; eksik düğüm ve döngü çekimserlik gerektirir. Özyinelemeli uygulama küçük grafiklerle sınırlıdır.

## Çözümlü örnek

a kaynak, b a'ya, c ise a ve b'ye atıf yapıyor. c tek köke sahip. a, c'ye atıf yaparsa döngü oluşur ve sonuç None olur.

## Yerel uygulama

1. [Uygulama kodunu](lab.py) oku; örneğin sonucunu tahmin et.
2. Bu klasörde çalıştır:

```sh
python -m unittest -v test_lab.py
```

3. [Regresyon testlerini](test_lab.py) incele ve her sınır durumunu belirle.
4. Bir sentetik girdiyi değiştir; beklenen ve gözlenen sonucu karşılaştır.

## Mini görev

Sınırlı iteratif gezinme yaz ve referansla karşılaştır.

## Tekrar soruları

- Sonuç hangi varsayımlara dayanıyor?
- Hangi sınır durumu kararı değiştirir?
- Bu model gerçek bir sistem hakkında neyi kanıtlamaz?

Sadece sentetik yerel veriler kullan; dış servis gerekmez.

[🇬🇧 English](notes.md)
