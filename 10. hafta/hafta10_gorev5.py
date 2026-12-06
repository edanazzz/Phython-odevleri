# Ders: Python ile Programlama
# Kurum: İstanbul Nişantaşı Üniversitesi
# Öğrenci: Eda Naz Gülarslan
# Numara: 20253005006
# Tarih: 06.12.2026
# Açıklama: Hafta 10 Lab - Görev 5: Sayısal Loto kupon üretimi ve 10.000 çekilişlik simülasyonun teorik olasılıklarla karşılaştırılması.

import math
import random


def kupon():
    """1-49 arasından tekrarsız 6 sayı seçer ve küçükten büyüğe sıralı liste döndürür."""
    secilenler = []
    while len(secilenler) < 6:
        sayi = random.randint(1, 49)
        if sayi not in secilenler:
            secilenler.append(sayi)
    return sorted(secilenler)


def isabet_sayisi(kupon1, kupon2):
    """İki kupon arasındaki ortak sayı adedini hesaplar ve döndürür."""
    isabet = 0
    for sayi in kupon1:
        if sayi in kupon2:
            isabet += 1
    return isabet


def simulasyon_yap(benim_kuponum, cekilis_sayisi=10_000):
    """Belirtilen sayıda çekiliş yaparak 0-6 isabet sayıları için 7 elemanlı sayaç listesi döndürür."""
    sayac = [0] * 7
    for _ in range(cekilis_sayisi):
        cekilen = kupon()
        tutan = isabet_sayisi(benim_kuponum, cekilen)
        sayac[tutan] += 1
    return sayac


def teorik_beklenen(cekilis_sayisi=10_000):
    """Hipergeometrik dağılım formülüyle 0-6 isabet için teorik beklenen çekiliş sayılarını döndürür."""
    toplam_kombinasyon = math.comb(49, 6)  # 13.983.816
    beklenenler = []
    for k in range(7):
        olasilik = (math.comb(6, k) * math.comb(43, 6 - k)) / toplam_kombinasyon
        beklenenler.append(round(olasilik * cekilis_sayisi))
    return beklenenler


def main():
    random.seed(2026)
    cekilis_sayisi = 10_000
    benim_kuponum = kupon()

    deneysel = simulasyon_yap(benim_kuponum, cekilis_sayisi)
    teorik = teorik_beklenen(cekilis_sayisi)

    print(f"Kuponum: {benim_kuponum}")
    print(f"\n{'İsabet':<8} | {'Simülasyon (10.000)':<20} | {'Teorik Beklenen'}")
    print("-" * 50)
    for k in range(7):
        print(f"{k:<8} | {deneysel[k]:<20} | {teorik[k]}")


if __name__ == "__main__":
    main()
