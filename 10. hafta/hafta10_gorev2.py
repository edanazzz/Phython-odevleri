# Ders: Python ile Programlama
# Kurum: İstanbul Nişantaşı Üniversitesi
# Öğrenci: Eda Naz Gülarslan
# Numara: 20253005006
# Tarih: 06.12.2026
# Açıklama: Hafta 10 Lab - Görev 2: Türkçe küçük harf dönüşümü ve 29 elemanlı sayaç listesiyle harf frekans histogramı.

ALFABE = "abcçdefgğhıijklmnoöprsştuüvyz"


def turkce_kucult(metin):
    """Metni Türkçe büyük-küçük harf kuralına (I->ı, İ->i) göre küçültür."""
    return metin.replace("I", "ı").replace("İ", "i").lower()


def harf_frekansi(metin):
    """29 elemanlı sayaç listesi ile her Türkçe harfin geçiş sayısını döndürür."""
    sayac = [0] * 29
    kucuk_metin = turkce_kucult(metin)
    for ch in kucuk_metin:
        indeks = ALFABE.find(ch)
        if indeks != -1:
            sayac[indeks] += 1
    return sayac


def en_sik_harf(sayac):
    """Sayaç listesindeki en yüksek frekansa sahip harfi ve tekrar sayısını döndürür."""
    en_buyuk_indeks = 0
    for i in range(1, len(sayac)):
        if sayac[i] > sayac[en_buyuk_indeks]:
            en_buyuk_indeks = i
    return ALFABE[en_buyuk_indeks], sayac[en_buyuk_indeks]


def main():
    metin = input("Metin: ")
    sayac = harf_frekansi(metin)

    for i in range(len(ALFABE)):
        if sayac[i] >= 3:
            print(f"{ALFABE[i]}: {'*' * sayac[i]} {sayac[i]}")

    toplam_harf = sum(sayac)
    sik_harf, sik_adet = en_sik_harf(sayac)
    print(f"Toplam {toplam_harf} harf")
    print(f"en sık: {sik_harf} ({sik_adet})")


if __name__ == "__main__":
    main()
