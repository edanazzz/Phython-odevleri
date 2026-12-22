import random


def zorluk_sec():
    print("\n=== MAYIN TARLASI ===")
    print("1 - Kolay (6x6, 5 mayın)")
    print("2 - Orta (8x8, 10 mayın)")
    print("3 - Zor (10x10, 20 mayın)")

    while True:
        secim = input("Zorluk seçin (1/2/3): ").strip()
        if secim == "1":
            return 6, 5
        elif secim == "2":
            return 8, 10
        elif secim == "3":
            return 10, 20
        else:
            print("Lütfen 1, 2 veya 3 girin.")


def tahta_olustur(boyut, karakter):
    tahta = []
    for i in range(boyut):
        satir = []
        for j in range(boyut):
            satir.append(karakter)
        tahta.append(satir)
    return tahta


def mayin_yerlestir(gercek, mayin_sayisi, ilk_satir, ilk_sutun):
    boyut = len(gercek)
    yerlesen = 0
    while yerlesen < mayin_sayisi:
        r = random.randint(0, boyut - 1)
        c = random.randint(0, boyut - 1)
        # İlk hamle ve hemen etrafındaki kareleri güvenli bırak
        if abs(r - ilk_satir) <= 1 and abs(c - ilk_sutun) <= 1:
            continue
        if gercek[r][c] != "M":
            gercek[r][c] = "M"
            yerlesen += 1


def sayilari_hesapla(gercek):
    boyut = len(gercek)
    for r in range(boyut):
        for c in range(boyut):
            if gercek[r][c] == "M":
                continue
            sayac = 0
            for i in range(r - 1, r + 2):
                for j in range(c - 1, c + 2):
                    if 0 <= i < boyut and 0 <= j < boyut:
                        if gercek[i][j] == "M":
                            sayac += 1
            gercek[r][c] = str(sayac)


def tahta_yazdir(gorunen, kalan_mayin):
    boyut = len(gorunen)
    print("\nKalan mayın:", kalan_mayin)

    print("    ", end="")
    for j in range(boyut):
        if j + 1 < 10:
            print(" " + str(j + 1) + " ", end="")
        else:
            print(str(j + 1) + " ", end="")
    print()

    print("    " + "---" * boyut)

    for i in range(boyut):
        if i + 1 < 10:
            print(" " + str(i + 1) + " |", end="")
        else:
            print(str(i + 1) + " |", end="")

        for j in range(boyut):
            print(" " + gorunen[i][j] + " ", end="")
        print()
    print()


def hucre_ac(gercek, gorunen, satir, sutun):
    if gercek[satir][sutun] == "M":
        return False

    boyut = len(gercek)
    bakilacaklar = [(satir, sutun)]

    while len(bakilacaklar) > 0:
        r, c = bakilacaklar.pop()
        if gorunen[r][c] != "#":
            continue

        if gercek[r][c] == "0":
            gorunen[r][c] = " "
            for i in range(r - 1, r + 2):
                for j in range(c - 1, c + 2):
                    if 0 <= i < boyut and 0 <= j < boyut:
                        if gorunen[i][j] == "#":
                            bakilacaklar.append((i, j))
        else:
            gorunen[r][c] = gercek[r][c]

    return True


def kazandi_mi(gercek, gorunen):
    boyut = len(gercek)
    for r in range(boyut):
        for c in range(boyut):
            if gercek[r][c] != "M" and (gorunen[r][c] == "#" or gorunen[r][c] == "F"):
                return False
    return True


def mayinlari_goster(gercek, gorunen, patlayan_r, patlayan_c):
    boyut = len(gercek)
    for r in range(boyut):
        for c in range(boyut):
            if r == patlayan_r and c == patlayan_c:
                gorunen[r][c] = "X"
            elif gercek[r][c] == "M" and gorunen[r][c] != "F":
                gorunen[r][c] = "*"
            elif gercek[r][c] != "M" and gorunen[r][c] == "F":
                gorunen[r][c] = "!"


def hamle_al(boyut):
    while True:
        giris = input("Hamle (satır sütun | b satır sütun | q): ").strip().lower().split()

        if len(giris) == 0:
            continue

        if giris[0] == "q":
            return "cikis", -1, -1

        if len(giris) == 2:
            islem = "ac"
            satir_yazi = giris[0]
            sutun_yazi = giris[1]
        elif len(giris) == 3 and giris[0] == "b":
            islem = "bayrak"
            satir_yazi = giris[1]
            sutun_yazi = giris[2]
        else:
            print("Hatalı giriş. Örnek: 2 4 veya b 2 4 veya q")
            continue

        try:
            satir = int(satir_yazi) - 1
            sutun = int(sutun_yazi) - 1
        except ValueError:
            print("Lütfen sayı girin.")
            continue

        if satir < 0 or satir >= boyut or sutun < 0 or sutun >= boyut:
            print("Koordinatlar 1 ile", boyut, "arasında olmalı.")
            continue

        return islem, satir, sutun


def oyun_oyna():
    boyut, mayin_sayisi = zorluk_sec()
    gercek = tahta_olustur(boyut, "0")
    gorunen = tahta_olustur(boyut, "#")

    ilk_hamle = True
    bayrak_sayisi = 0

    print("\nKomutlar:")
    print("satır sütun -> hücre aç (örnek: 3 4)")
    print("b satır sütun -> bayrak koy/kaldır (örnek: b 3 4)")
    print("q -> çıkış")

    while True:
        tahta_yazdir(gorunen, mayin_sayisi - bayrak_sayisi)
        islem, r, c = hamle_al(boyut)

        if islem == "cikis":
            print("Oyundan çıkıldı.")
            return

        if islem == "bayrak":
            if gorunen[r][c] == "#":
                gorunen[r][c] = "F"
                bayrak_sayisi += 1
            elif gorunen[r][c] == "F":
                gorunen[r][c] = "#"
                bayrak_sayisi -= 1
            else:
                print("Açık hücreye bayrak konulamaz.")
            continue

        if gorunen[r][c] == "F":
            print("Bu hücrede bayrak var, önce 'b' ile kaldırın.")
            continue
        if gorunen[r][c] != "#":
            print("Bu hücre zaten açık.")
            continue

        if ilk_hamle:
            mayin_yerlestir(gercek, mayin_sayisi, r, c)
            sayilari_hesapla(gercek)
            ilk_hamle = False

        hayatta = hucre_ac(gercek, gorunen, r, c)
        if not hayatta:
            mayinlari_goster(gercek, gorunen, r, c)
            tahta_yazdir(gorunen, mayin_sayisi - bayrak_sayisi)
            print("Mayına bastın! Oyun bitti. (*: mayın, X: patlayan, !: yanlış bayrak)")
            return

        if kazandi_mi(gercek, gorunen):
            for i in range(boyut):
                for j in range(boyut):
                    if gercek[i][j] == "M":
                        gorunen[i][j] = "F"
            tahta_yazdir(gorunen, 0)
            print("Tebrikler! Tüm güvenli hücreleri açtın ve kazandın.")
            return


while True:
    oyun_oyna()
    tekrar = input("\nTekrar oynamak ister misin? (e/h): ").strip().lower()
    if tekrar != "e":
        print("Görüşmek üzere!")
        break
