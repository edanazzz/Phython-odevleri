# Ders: Python ile Programlama
# Kurum: İstanbul Nişantaşı Üniversitesi
# Öğrenci: Eda Naz Gülarslan
# Numara: 20253005006
# Tarih: 06.12.2026
# Açıklama: Hafta 10 Lab - Bonus: Eratosten kalburu algoritması ile 2-100 arasındaki asal sayıları bulma.


def eratosten_kalburu(sinir=100):
    """[True] * (sinir + 1) listesi kullanarak sinir değerine kadar olan asal sayıları döndürür."""
    asal_mi = [True] * (sinir + 1)
    asal_mi[0] = False
    asal_mi[1] = False

    p = 2
    while p * p <= sinir:
        if asal_mi[p]:
            for kat in range(p * p, sinir + 1, p):
                asal_mi[kat] = False
        p += 1

    return [sayi for sayi in range(2, sinir + 1) if asal_mi[sayi]]


def main():
    asallar = eratosten_kalburu(100)
    print(f"Toplam {len(asallar)} asal sayı bulundu:")
    print(asallar)


if __name__ == "__main__":
    main()
