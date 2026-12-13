# Ad Soyad: Eda Naz Gülarslan
# Numara: 20253005006
# Tarih: 13.12.2026
# Açıklama: Sinema salonu koltuk rezervasyon, iptal ve doluluk takip sistemi.

def kod_coz(kod):
    """'C4' gibi bir koltuk kodunu [satır, sütun] indekslerine çevirir. Geçersizse None döndürür."""
    kod = kod.strip().upper()
    if len(kod) < 2:
        return None
        
    harfler = "ABCDE"
    satir_harfi = kod[0]
    koltuk_no_str = kod[1:]
    
    satir_indeks = harfler.find(satir_harfi)
    if satir_indeks == -1 or not koltuk_no_str.isdigit():
        return None
        
    koltuk_no = int(koltuk_no_str)
    if koltuk_no < 1 or koltuk_no > 8:
        return None
        
    return [satir_indeks, koltuk_no - 1]

def plan_yazdir(salon):
    """Sinema salonunun güncel koltuk durumunu ekrana yazdırır."""
    harfler = "ABCDE"
    print("  1 2 3 4 5 6 7 8")
    for i in range(len(salon)):
        print(harfler[i], end=" ")
        for j in range(len(salon[i])):
            print(salon[i][j], end=" ")
        print()

def istatistik_goster(salon):
    """Salonun doluluk oranını ve en boş sırasını hesaplayıp ekrana yazdırır."""
    harfler = "ABCDE"
    toplam_koltuk = len(salon) * len(salon[0])
    dolu_sayisi = 0
    en_bos_satir_indeks = 0
    maks_bos = -1
    
    for i in range(len(salon)):
        satir_bos = 0
        for j in range(len(salon[i])):
            if salon[i][j] == "x":
                dolu_sayisi += 1
            else:
                satir_bos += 1
        if satir_bos > maks_bos:
            maks_bos = satir_bos
            en_bos_satir_indeks = i
            
    oran = (dolu_sayisi / toplam_koltuk) * 100
    print(f"Doluluk: {dolu_sayisi}/{toplam_koltuk} = %{oran:.1f}  En boş sıra: {harfler[en_bos_satir_indeks]}")

def koltuk_ayir(salon, kod):
    """Belirtilen koltuğu rezerve eder."""
    konum = kod_coz(kod)
    if konum is None:
        print(f"{kod} -> Geçersiz koltuk")
        return
    r, c = konum[0], konum[1]
    if salon[r][c] == "x":
        print(f"{kod} -> {kod.upper()} dolu")
    else:
        salon[r][c] = "x"
        print(f"{kod.upper()} ayrıldı")

def koltuk_iptal(salon, kod):
    """Belirtilen koltuğun rezervasyonunu iptal eder."""
    konum = kod_coz(kod)
    if konum is None:
        print(f"{kod} -> Geçersiz koltuk")
        return
    r, c = konum[0], konum[1]
    if salon[r][c] == ".":
        print(f"{kod.upper()} zaten boş")
    else:
        salon[r][c] = "."
        print(f"{kod.upper()} iptal edildi")

# --- Ana Program ---
if __name__ == "__main__":
    salon = [["." for _ in range(8)] for _ in range(5)]
    
    # Örnek senaryo testi
    print("--- Örnek Senaryo Testi ---")
    koltuk_ayir(salon, "C4")
    koltuk_ayir(salon, "C5")
    koltuk_ayir(salon, "c4")
    koltuk_ayir(salon, "F1")
    koltuk_ayir(salon, "A9")
    koltuk_ayir(salon, "A1")
    koltuk_ayir(salon, "A2")
    plan_yazdir(salon)
    istatistik_goster(salon)
    
    # Etkileşimli menü döngüsü
    while True:
        print("\n1- Koltuk Ayır | 2- İptal Et | 3- Salon Planı | 4- Doluluk & En Boş Sıra | 0- Çıkış")
        secim = input("Seçiminiz: ").strip()
        if secim == "1":
            k = input("Koltuk kodu (örn. B3): ")
            koltuk_ayir(salon, k)
        elif secim == "2":
            k = input("İptal edilecek koltuk kodu: ")
            koltuk_iptal(salon, k)
        elif secim == "3":
            plan_yazdir(salon)
        elif secim == "4":
            istatistik_goster(salon)
        elif secim == "0":
            print("Programdan çıkılıyor...")
            break
        else:
            print("Geçersiz seçim!")
