# Ad Soyad: Eda Naz Gülarslan
# Numara: 20253005006
# Tarih: 13.12.2026
# Açıklama: Conway'in Hayat Oyunu (Game of Life) simülasyonu.

def komsu_say(t, i, j):
    """t tahtasındaki (i, j) hücresinin 8 komşusundaki canlı hücre sayısını döndürür."""
    satir_sayisi = len(t)
    sutun_sayisi = len(t[0])
    canli_komsu = 0
    
    for di in [-1, 0, 1]:
        for dj in [-1, 0, 1]:
            if di == 0 and dj == 0:
                continue
            ni = i + di
            nj = j + dj
            if 0 <= ni < satir_sayisi and 0 <= nj < sutun_sayisi:
                canli_komsu += t[ni][nj]
                
    return canli_komsu

def sonraki_nesil(t):
    """Mevcut tahtayı değiştirmeden bir sonraki neslin matrisini hesaplayıp döndürür."""
    satir_sayisi = len(t)
    sutun_sayisi = len(t[0])
    yeni_tahta = [[0 for _ in range(sutun_sayisi)] for _ in range(satir_sayisi)]
    
    for i in range(satir_sayisi):
        for j in range(sutun_sayisi):
            komsu = komsu_say(t, i, j)
            if t[i][j] == 1:
                if komsu == 2 or komsu == 3:
                    yeni_tahta[i][j] = 1
            else:
                if komsu == 3:
                    yeni_tahta[i][j] = 1
                    
    return yeni_tahta

def tahta_ciz(t):
    """Tahtayı canlılar için '■', ölüler için '·' kullanarak ekrana çizer."""
    for i in range(len(t)):
        for j in range(len(t[i])):
            sembol = "■" if t[i][j] == 1 else "·"
            print(sembol, end=" ")
        print()

# --- Test Alanı ---
if __name__ == "__main__":
    tahta = [[0 for _ in range(8)] for _ in range(8)]
    
    # Planör (Glider) başlangıç koordinatları
    baslangic_canlilar = [(0, 1), (1, 2), (2, 0), (2, 1), (2, 2)]
    for r, c in baslangic_canlilar:
        tahta[r][c] = 1
        
    print("--- Nesil 0 (Başlangıç) ---")
    tahta_ciz(tahta)
    
    for nesil in range(1, 5):
        tahta = sonraki_nesil(tahta)
        print(f"\n--- Nesil {nesil} ---")
        tahta_ciz(tahta)
