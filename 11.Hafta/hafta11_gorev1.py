# Ad Soyad: Eda Naz Gülarslan
# Numara: 20253005006
# Tarih: 13.12.2026
# Açıklama: İki boyutlu matrisleri hizalı yazdırma, satır/sütun toplamları ve en büyük elemanı bulma işlemleri.

def yazdir(m):
    """Matrisin her elemanını 3 karakterlik alanda hizalı şekilde ekrana yazdırır."""
    for i in range(len(m)):
        for j in range(len(m[i])):
            print(f"{m[i][j]:3d}", end=" ")
        print()

def satir_toplamlari(m):
    """Matristeki her bir satırın toplamını hesaplayıp liste olarak döndürür."""
    toplamlar = []
    for i in range(len(m)):
        satir_top = 0
        for j in range(len(m[i])):
            satir_top += m[i][j]
        toplamlar.append(satir_top)
    return toplamlar

def sutun_toplamlari(m):
    """Matristeki her bir sütunun toplamını hesaplayıp liste olarak döndürür."""
    if len(m) == 0:
        return []
    satir_sayisi = len(m)
    sutun_sayisi = len(m[0])
    toplamlar = [0 for _ in range(sutun_sayisi)]
    
    for j in range(sutun_sayisi):
        for i in range(satir_sayisi):
            toplamlar[j] += m[i][j]
    return toplamlar

def en_buyuk(m):
    """Matristeki en büyük değeri ve bu değerin bulunduğu tüm [satır, sütun] konumlarını döndürür."""
    maks_deger = m[0][0]
    konumlar = []
    
    for i in range(len(m)):
        for j in range(len(m[i])):
            if m[i][j] > maks_deger:
                maks_deger = m[i][j]
                konumlar = [[i, j]]
            elif m[i][j] == maks_deger:
                konumlar.append([i, j])
                
    return maks_deger, konumlar

# --- Test Alanı ---
if __name__ == "__main__":
    matris1 = [
        [3, 8, 1, 5],
        [7, 2, 9, 4],
        [4, 6, 5, 0]
    ]
    print("--- Örnek Matris (3x4) ---")
    yazdir(matris1)
    print("Satırlar:", satir_toplamlari(matris1))
    print("Sütunlar:", sutun_toplamlari(matris1))
    deger, yerler = en_buyuk(matris1)
    print(f"En büyük: {deger} -> {yerler}\n")

    # Farklı boyutlu dikdörtgen matris testi (4x2)
    matris2 = [
        [12, 5],
        [3, 12],
        [8, 1],
        [4, 9]
    ]
    print("--- Farklı Boyutlu Matris (4x2) ---")
    yazdir(matris2)
    print("Satırlar:", satir_toplamlari(matris2))
    print("Sütunlar:", sutun_toplamlari(matris2))
    deger2, yerler2 = en_buyuk(matris2)
    print(f"En büyük: {deger2} -> {yerler2}")
