# Gün 53 — İddia Kanıtı Çelişkisi ve Çekimserlik

## Öğrenme hedefi

Normalleştirilmiş iddiaları yetkili kanıtlarla karşılaştır. Bağımsız kaynaklar çelişiyorsa çoğunluk oylaması yerine çekimser kal. Eksik veya kapsam dışı veri iddiayı doğrulamaz.

## Çözümlü örnek

İki izinli kaynak aynı sayı için 12 ve 15 veriyorsa çekimser kal; izinsiz kaynak değerlendirmeye katılmaz.

## Yerel uygulama

`claim_review.py` dosyasındaki sentetik örnekleri çalıştır. Önce sonucu tahmin et, ardından assertion sonuçlarıyla karşılaştır. Gerçek sistem, ağ bağlantısı veya kimlik bilgisi gerekmez.

## Tekrar soruları

1. Olumlu bir sonuca varmadan önce hangi değişmez koşul doğrulanmalı?
2. Örnekteki sınır durumunun sonucu nedir?
3. Bu model hangi sonuçları desteklemez?

## Mini görev

Uygun olduğu ölçüde boş girdi, tam sınır ve çelişkili girdi için birer örnek ekle. Çalıştırmadan önce beklenen sonucu yaz.

## Sınırlamalar

Bu bir eğitim modelidir; üretim güvenlik kontrolü değildir. Bilinmeyen sonuçları doğrulanmış negatiflerden ayır.
