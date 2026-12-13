# Ad Soyad: Eda Naz Gülarslan
# Numara: 20253005006
# Tarih: 13.12.2026
# Açıklama: Tkinter ile 3x3 düğmeli iki kişilik XOX oyunu.

import tkinter as tk
from tkinter import messagebox

def kazanan_kontrol(tahta):
    """8 hat kontrolü ile kazanan oyuncuyu ('X' veya 'O') veya None döndürür."""
    # Satır ve sütun kontrolleri
    for i in range(3):
        if tahta[i][0] == tahta[i][1] == tahta[i][2] != "":
            return tahta[i][0]
        if tahta[0][i] == tahta[1][i] == tahta[2][i] != "":
            return tahta[0][i]
            
    # Çapraz kontroller
    if tahta[0][0] == tahta[1][1] == tahta[2][2] != "":
        return tahta[0][0]
    if tahta[0][2] == tahta[1][1] == tahta[2][0] != "":
        return tahta[0][2]
        
    return None

def tahta_dolu_mu(tahta):
    """Tahtada boş hücre kalıp kalmadığını kontrol eder."""
    for i in range(len(tahta)):
        for j in range(len(tahta[i])):
            if tahta[i][j] == "":
                return False
    return True

def oyunu_sifirla(tahta, dugmeler, durum):
    """Tahtayı ve düğmeleri başlangıç durumuna getirir."""
    durum[0] = "X"
    for i in range(3):
        for j in range(3):
            tahta[i][j] = ""
            dugmeler[i][j].config(text="", state="normal")

def tikla(r, c, tahta, dugmeler, durum):
    """Düğmeye tıklandığında hamleyi işler ve oyun durumunu denetler."""
    if tahta[r][c] != "":
        return
        
    oyuncu = durum[0]
    tahta[r][c] = oyuncu
    dugmeler[r][c].config(text=oyuncu)
    
    kazanan = kazanan_kontrol(tahta)
    if kazanan is not None:
        messagebox.showinfo("Oyun Bitti", f"Tebrikler! Oyuncu {kazanan} kazandı!")
        oyunu_sifirla(tahta, dugmeler, durum)
        return
        
    if tahta_dolu_mu(tahta):
        messagebox.showinfo("Oyun Bitti", "Oyun berabere!")
        oyunu_sifirla(tahta, dugmeler, durum)
        return
        
    durum[0] = "O" if oyuncu == "X" else "X"

if __name__ == "__main__":
    pencere = tk.Tk()
    pencere.title("XOX Oyunu")
    
    tahta = [["" for _ in range(3)] for _ in range(3)]
    dugmeler = [[None for _ in range(3)] for _ in range(3)]
    sira = ["X"]  # Değiştirilebilir sıra tutucu
    
    for i in range(3):
        for j in range(3):
            btn = tk.Button(
                pencere,
                text="",
                font=("Arial", 24, "bold"),
                width=5,
                height=2,
                command=lambda r=i, c=j: tikla(r, c, tahta, dugmeler, sira)
            )
            btn.grid(row=i, column=j)
            dugmeler[i][j] = btn
            
    pencere.mainloop()
