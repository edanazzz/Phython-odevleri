# Ders: Python ile Programlama
# Kurum: İstanbul Nişantaşı Üniversitesi
# Öğrenci: Eda Naz Gülarslan
# Numara:20253005006 
# Tarih: 06.12.2026
# Açıklama: Hafta 10 Lab - Görev 1: Not listesi için ortalama, medyan, mod, aralık ve ortalamanın üstündeki notları bulma.


def ortalama(notlar):
    """Not listesinin aritmetik ortalamasını hesaplar ve döndürür."""
    return sum(notlar) / len(notlar)


def medyan(notlar):
    """Orijinal listeyi bozmadan sıralı kopya üzerinden medyanı hesaplar ve döndürür."""
    sirali = sorted(notlar)
    n = len(sirali)
    orta = n // 2
    if n % 2 == 1:
        return float(sirali[orta])
    return (sirali[orta - 1] + sirali[orta]) / 2


def mod(notlar):
    """Liste içinde en sık tekrar eden notu count() metoduyla bulur ve döndürür."""
    en_cok_tekrar = 0
    mod_degeri = notlar[0]
    for not_degeri in notlar:
        tekrar = notlar.count(not_degeri)
        if tekrar > en_cok_tekrar:
            en_cok_tekrar = tekrar
            mod_degeri = not_degeri
    return mod_degeri


def aralik(notlar):
    """En yüksek ve en düşük not arasındaki farkı (açıklığı) döndürür."""
    return max(notlar) - min(notlar)


def ortalamanin_ustu(notlar, ort):
    """Liste kavraması kullanarak ortalamanın üzerindeki notları döndürür."""
    return [n for n in notlar if n > ort]


def main():
    notlar = [int(t) for t in input("Notlar: ").split()]
    if not notlar:
        print("Not listesi boş olamaz.")
        return

    ort = ortalama(notlar)
    med = medyan(notlar)
    mod_sonuc = mod(notlar)
    ust_notlar = ortalamanin_ustu(notlar, ort)
    aralik_sonuc = aralik(notlar)

    print(f"n = {len(notlar)}  ortalama = {ort:.2f}  medyan = {med}  mod = {mod_sonuc}")
    print(f"Ortalamanın üstü: {ust_notlar}")
    print(f"aralık = {aralik_sonuc}")


if __name__ == "__main__":
    main()
