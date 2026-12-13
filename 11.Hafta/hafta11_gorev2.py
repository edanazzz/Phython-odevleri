# Ad Soyad: Eda Naz Gülarslan
# Numara: 20253005006
# Tarih: 13.12.2026
# Açıklama: Genel matris çarpımı ve birim matris oluşturma fonksiyonları.

def carp(A, B):
    """r x n boyutlu A matrisi ile n x c boyutlu B matrisini çarpar. Boyutlar uyumsuzsa None döndürür."""
    r = len(A)
    n_A = len(A[0])
    n_B = len(B)
    c = len(B[0])
    
    if n_A != n_B:
        return None
    
    # Sonuç matrisini list comprehension ile oluşturma
    C = [[0 for _ in range(c)] for _ in range(r)]
    
    for i in range(r):
        for j in range(c):
            for k in range(n_A):
                C[i][j] += A[i][k] * B[k][j]
    return C

def birim(n):
    """n x n boyutunda birim matris oluşturup döndürür."""
    I = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    return I

# --- Test Alanı ---
if __name__ == "__main__":
    A = [[1, 2, 3], [4, 5, 6]]
    B = [[7, 8], [9, 10], [11, 12]]
    
    print("carp(A, B) ->", carp(A, B))
    print("carp(A, A) ->", carp(A, A))
    print("carp(A, birim(3)) == A ->", carp(A, birim(3)) == A)
    
    # Farklı boyutlu test (3x2 ve 2x3)
    X = [[2, 0], [1, 3], [4, -1]]
    Y = [[1, 2, 3], [4, 5, 6]]
    print("Farklı boyut carp(X, Y) ->", carp(X, Y))
