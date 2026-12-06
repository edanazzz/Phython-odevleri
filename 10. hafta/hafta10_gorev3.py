# Ders: Python ile Programlama
# Kurum: İstanbul Nişantaşı Üniversitesi
# Öğrenci: Eda Naz Gülarslan
# Numara:20253005006 
# Tarih: 06.12.2026
# Açıklama: Hafta 10 Lab - Görev 3: Doğrusal (lineer) ve ikili arama algoritmalarının adım sayısı karşılaştırması.

import random


def lineer_ara(liste, hedef):
    """Listeyi baştan sona tarayarak hedefi arar; (indeks, adım_sayısı) döndürür."""
    adim = 0
    for i in range(len(liste)):
        adim += 1
        if liste[i] == hedef:
            return i, adim
    return -1, adim


def ikili_ara(liste, hedef):
    """Sıralı listede arama aralığını her adımda yarıya indirerek hedefi arar; (indeks, adım_sayısı) döndürür."""
    sol = 0
    sag = len(liste) - 1
    adim = 0
    while sol <= sag:
        adim += 1
        orta = (sol + sag) // 2
        if liste[orta] == hedef:
            return orta, adim
        elif liste[orta] < hedef:
            sol = orta + 1
        else:
            sag = orta - 1
    return -1, adim


def main():
    random.seed(2026)
    liste = sorted(random.sample(range(1, 1_000_001), 100_000))

    test_indeksleri = range(0, 100_000, 5000)  # 0, 5000, ..., 95000 (20 eleman)
    toplam_lineer = 0
    toplam_ikili = 0

    for idx in test_indeksleri:
        hedef = liste[idx]
        _, adim_l = lineer_ara(liste, hedef)
        _, adim_i = ikili_ara(liste, hedef)
        toplam_lineer += adim_l
        toplam_ikili += adim_i

    ort_lineer = toplam_lineer / len(test_indeksleri)
    ort_ikili = toplam_ikili / len(test_indeksleri)

    _, olmayan_lineer = lineer_ara(liste, -5)
    _, olmayan_ikili = ikili_ara(liste, -5)

    print(f"Ortalama adım (20 arama)  doğrusal: {ort_lineer:.1f}   ikili: {ort_ikili:.1f}")
    print(f"Olmayan eleman (-5)       doğrusal: {olmayan_lineer}   ikili: {olmayan_ikili}")
    print(
        "Yorum: Sıralı büyük veri kümelerinde ikili arama her adımda arama uzayını yarıya indirdiği "
        "için (O(log n)), baştan sona tarayan doğrusal aramaya (O(n)) kıyasla binlerce kat daha az adımda sonuca ulaşır."
    )


if __name__ == "__main__":
    main()
