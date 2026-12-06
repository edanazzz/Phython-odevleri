# Ders: Python ile Programlama
# Kurum: İstanbul Nişantaşı Üniversitesi
# Öğrenci: Eda Naz Gülarslan
# Numara: 20253005006
# Tarih: 06.12.2026
# Açıklama: Hafta 10 Lab - Görev 4: Erken durmalı kabarcık sıralaması ve seçmeli sıralamanın karşılaştırma/takas analizi.


def kabarcik_sirala(liste):
    """Listeyi yerinde kabarcık sıralamasıyla sıralar (takas olmazsa erken durur); (karşılaştırma, takas) döndürür."""
    n = len(liste)
    karsilastirma = 0
    takas = 0

    for i in range(n - 1):
        takas_yapildi = False
        for j in range(n - 1 - i):
            karsilastirma += 1
            if liste[j] > liste[j + 1]:
                liste[j], liste[j + 1] = liste[j + 1], liste[j]
                takas += 1
                takas_yapildi = True
        if not takas_yapildi:
            break

    return karsilastirma, takas


def secmeli_sirala(liste):
    """Listeyi yerinde seçmeli sıralamayla sıralar (yalnızca farklı indeksleri takas eder); (karşılaştırma, takas) döndürür."""
    n = len(liste)
    karsilastirma = 0
    takas = 0

    for i in range(n - 1):
        min_indeks = i
        for j in range(i + 1, n):
            karsilastirma += 1
            if liste[j] < liste[min_indeks]:
                min_indeks = j
        if min_indeks != i:
            liste[i], liste[min_indeks] = liste[min_indeks], liste[i]
            takas += 1

    return karsilastirma, takas


def main():
    test_listeleri = [
        [5, 2, 9, 1, 7, 3],
        [1, 2, 3, 4, 5, 6],
        [6, 5, 4, 3, 2, 1],
    ]

    print(f"{'Liste':<22} | {'Kabarcık (karş., takas)':<24} | {'Seçmeli (karş., takas)'}")
    print("-" * 74)

    for orijinal in test_listeleri:
        kopya_kabarcik = orijinal.copy()
        kopya_secmeli = orijinal.copy()

        sonuc_kabarcik = kabarcik_sirala(kopya_kabarcik)
        sonuc_secmeli = secmeli_sirala(kopya_secmeli)

        print(f"{str(orijinal):<22} | {str(sonuc_kabarcik):<24} | {str(sonuc_secmeli)}")


if __name__ == "__main__":
    main()
