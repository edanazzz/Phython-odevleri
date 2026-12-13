# Ad Soyad: Eda Naz Gülarslan
# Numara: 20253005006
# Tarih: 13.12.2026
# Açıklama: Sihirli kare kontrolü ve tek boyutlu n değerleri için Siyam yöntemiyle sihirli kare üretimi.

def sihirli_mi(m):
    """n x n matrisin sihirli kare olup olmadığını denetler."""
    n = len(m)
    # Kare matris kontrolü
    for satir in m:
        if len(satir) != n:
            return False
            
    # 1'den n^2'ye kadar olan sayıların tam bir kez geçme kontrolü
    gorulenler = [False for _ in range(n * n + 1)]
    for i in range(n):
        for j in range(n):
            val = m[i][j]
            if val < 1 or val > n * n or gorulenler[val]:
                return False
            gorulenler[val] = True
            
    sihirli_sabit = n * (n * n + 1) // 2
    
    # Satır ve sütun toplamları kontrolü
    for i in range(n):
        satir_top = 0
        sutun_top = 0
        for j in range(n):
            satir_top += m[i][j]
            sutun_top += m[j][i]
        if satir_top != sihirli_sabit or sutun_top != sihirli_sabit:
            return False
            
    # Ana köşegen ve yedek köşegen toplamları kontrolü
    ana_kosegen = 0
    yedek_kosegen = 0
    for i in range(n):
        ana_kosegen += m[i][i]
        yedek_kosegen += m[i][n - 1 - i]
        
    if ana_kosegen != sihirli_sabit or yedek_kosegen != sihirli_sabit:
        return False
        
    return True

def siyam(n):
    """Tek n değeri için Siyam yöntemiyle n x n sihirli kare üretir."""
    if n % 2 == 0 or n < 1:
        return None
        
    kare = [[0 for _ in range(n)] for _ in range(n)]
    
    satir = 0
    sutun = n // 2
    
    for sayi in range(1, n * n + 1):
        kare[satir][sutun] = sayi
        
        yeni_satir = (satir - 1) % n
        yeni_sutun = (sutun + 1) % n
        
        if kare[yeni_satir][yeni_sutun] != 0:
            satir = (satir + 1) % n
        else:
            satir = yeni_satir
            sutun = yeni_sutun
            
    return kare

# --- Test Alanı ---
if __name__ == "__main__":
    ornek = [[2, 7, 6], [9, 5, 1], [4, 3, 8]]
    print("sihirli_mi([[2, 7, 6], [9, 5, 1], [4, 3, 8]]):", sihirli_mi(ornek))
    
    kare5 = siyam(5)
    print("\n--- Siyam(5) ---")
    for s in kare5:
        for eleman in s:
            print(f"{eleman:3d}", end=" ")
        print()
    print("Sihirli mi?:", sihirli_mi(kare5))
    
    # Farklı boyut testi (n=3)
    kare3 = siyam(3)
    print("\n--- Siyam(3) ---")
    for s in kare3:
        print(s)
    print("Sihirli mi?:", sihirli_mi(kare3))
