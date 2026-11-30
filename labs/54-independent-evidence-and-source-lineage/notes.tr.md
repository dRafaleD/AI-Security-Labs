# Gün 54 — Bağımsız Kanıt ve Kaynak Soyu

## Temel kavram

İzinli kanıtları atıf sayısına değil güvenilir kök kaynağa göre grupla. Çelişki varsa çoğunluğa bakmadan çekimser kal; bilinmeyen kök bağımsız doğrulama değildir.

## Çözümlü örnek

Üç kaynak aynı A kökünden 7 değerini veriyorsa bağımsız kök sayısı birdir. B kökü 8 verirse çelişki oluşur.

## Yerel uygulama

```sh
python lineage.py
python -m unittest -v test_lab.py
```

[Uygulama](lineage.py) ve [regresyon testlerini](test_lab.py) incele. Çalıştırmadan önce negatif ve sınır durumlarının sonucunu tahmin et.

## Mini görev

İzinsiz ve çelişkili bir kaynak ekle; izinli sonucu neden değiştirememesi gerektiğini açıkla.

## Sınırlamalar

Yalnızca sentetik verileri kullan. Varsayımları ve bilinmeyen sonuçları ayrı kaydet; bu model üretim kontrolü değildir.
