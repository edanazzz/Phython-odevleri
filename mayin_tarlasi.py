import random

KAPALI = "#"
MAYIN = "M"
BAYRAK = "F"
BOS = " "


def zorluk_sec():
    """Kullanıcıdan zorluk seviyesi alır ve (boyut, mayin_sayisi) döndürür."""
    secenekler = {
        "1": (6, 5),
        "2": (8, 10),
        "3": (10, 20),
    }
    print("\n=== MAYIN TARLASI ===")
    print("1 - Kolay (6x6, 5 mayın)")
    print("2 - Orta  (8x8, 10 mayın)")
    print("3 - Zor   (10x10, 20 mayın)")

    while True:
        secim = input("Zorluk seçin (1/2/3): ").strip()
        if secim in secenekler:
            return secenekler[secim]
        print("Lütfen 1, 2 veya 3 girin.")


def tahta_olustur(boyut, dolgu):
    """Bağımsız satırlardan oluşan boyut x boyut 2B liste üretir."""
    return [[dolgu for _ in range(boyut)] for _ in range(boyut)]


def mayinlari_yerlestir(gercek_tahta, mayin_sayisi, ilk_satir, ilk_sutun):
    """İlk hamle ve yeterli alan varsa çevresi güvenli kalacak şekilde mayın dizer."""
    boyut = len(gercek_tahta)
    if boyut * boyut - 9 >= mayin_sayisi:
        yasakli = {
            (r, c)
            for r in range(ilk_satir - 1, ilk_satir + 2)
            for c in range(ilk_sutun - 1, ilk_sutun + 2)
            if 0 <= r < boyut and 0 <= c < boyut
        }
    else:
        yasakli = {(ilk_satir, ilk_sutun)}

    yerlesen = 0
    while yerlesen < mayin_sayisi:
        r = random.randint(0, boyut - 1)
        c = random.randint(0, boyut - 1)
        if (r, c) not in yasakli and gercek_tahta[r][c] != MAYIN:
            gercek_tahta[r][c] = MAYIN
            yerlesen += 1


def sayilari_hesapla(gercek_tahta):
    """Mayın olmayan her hücrenin 8 komşusundaki mayın sayısını hesaplar."""
    boyut = len(gercek_tahta)
    for r in range(boyut):
        for c in range(boyut):
            if gercek_tahta[r][c] == MAYIN:
                continue
            sayac = 0
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    if dr == 0 and dc == 0:
                        continue
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < boyut and 0 <= nc < boyut:
                        if gercek_tahta[nr][nc] == MAYIN:
                            sayac += 1
            gercek_tahta[r][c] = str(sayac)


def tahta_yazdir(gorunen_tahta, kalan_mayin):
    """Tahtayı 1-tabanlı satır ve sütun başlıklarıyla hizalı biçimde yazdırır."""
    boyut = len(gorunen_tahta)
    print(f"\nKalan mayın (bayraklara göre): {kalan_mayin}")
    print("    " + " ".join(f"{c + 1:2d}" for c in range(boyut)))
    print("    " + "---" * boyut)
    for r in range(boyut):
        satir_str = " ".join(f"{gorunen_tahta[r][c]:>2s}" for c in range(boyut))
        print(f"{r + 1:2d} |{satir_str}")
    print()


def hucre_ac(gercek_tahta, gorunen_tahta, satir, sutun):
    """Hücreyi açar; boş ise komşularını zincirleme açar. Mayına basılırsa False döner."""
    if gercek_tahta[satir][sutun] == MAYIN:
        return False

    boyut = len(gercek_tahta)
    yigin = [(satir, sutun)]

    while yigin:
        r, c = yigin.pop()
        if gorunen_tahta[r][c] != KAPALI:
            continue

        deger = gercek_tahta[r][c]
        if deger == "0":
            gorunen_tahta[r][c] = BOS
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    if dr == 0 and dc == 0:
                        continue
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < boyut and 0 <= nc < boyut:
                        if gorunen_tahta[nr][nc] == KAPALI:
                            yigin.append((nr, nc))
        else:
            gorunen_tahta[r][c] = deger

    return True


def kazandi_mi(gercek_tahta, gorunen_tahta):
    """Mayın dışındaki tüm hücreler açıldıysa True döner."""
    boyut = len(gercek_tahta)
    for r in range(boyut):
        for c in range(boyut):
            if gercek_tahta[r][c] != MAYIN and gorunen_tahta[r][c] in (KAPALI, BAYRAK):
                return False
    return True


def mayinlari_goster(gercek_tahta, gorunen_tahta, patlayan=None):
    """Oyun bittiğinde mayınların ve hatalı bayrakların yerini işaretler."""
    boyut = len(gercek_tahta)
    for r in range(boyut):
        for c in range(boyut):
            if patlayan and (r, c) == patlayan:
                gorunen_tahta[r][c] = "X"
            elif gercek_tahta[r][c] == MAYIN and gorunen_tahta[r][c] != BAYRAK:
                gorunen_tahta[r][c] = "*"
            elif gercek_tahta[r][c] != MAYIN and gorunen_tahta[r][c] == BAYRAK:
                gorunen_tahta[r][c] = "!"


def hamle_al(boyut):
    """Kullanıcıdan geçerli bir hamle alır: (islem, satir_idx, sutun_idx)."""
    while True:
        giris = input("Hamle (satır sütun | b satır sütun | q): ").strip().lower().split()
        if not giris:
            continue
        if giris[0] == "q":
            return "cikis", None, None

        if len(giris) == 2:
            islem = "ac"
            s_str, c_str = giris
        elif len(giris) == 3 and giris[0] in ("a", "b"):
            islem = "ac" if giris[0] == "a" else "bayrak"
            s_str, c_str = giris[1], giris[2]
        else:
            print("Geçersiz giriş! Örnek: '2 4' (aç), 'b 2 4' (bayrak), 'q' (çıkış).")
            continue

        try:
            satir = int(s_str) - 1
            sutun = int(c_str) - 1
        except ValueError:
            print("Satır ve sütun için tam sayı girmelisiniz.")
            continue

        if not (0 <= satir < boyut and 0 <= sutun < boyut):
            print(f"Koordinatlar 1 ile {boyut} arasında olmalıdır.")
            continue

        return islem, satir, sutun


def oyun_baslat():
    boyut, mayin_sayisi = zorluk_sec()
    gercek_tahta = tahta_olustur(boyut, "0")
    gorunen_tahta = tahta_olustur(boyut, KAPALI)

    ilk_hamle = True
    bayrak_sayisi = 0

    print("\nKomutlar:")
    print("  satır sütun   -> Hücreyi aç (örnek: 3 4)")
    print("  b satır sütun -> Bayrak koy / kaldır (örnek: b 3 4)")
    print("  q             -> Çıkış")

    while True:
        tahta_yazdir(gorunen_tahta, mayin_sayisi - bayrak_sayisi)
        islem, r, c = hamle_al(boyut)

        if islem == "cikis":
            print("Oyundan çıkıldı.")
            return

        if islem == "bayrak":
            if gorunen_tahta[r][c] == KAPALI:
                gorunen_tahta[r][c] = BAYRAK
                bayrak_sayisi += 1
            elif gorunen_tahta[r][c] == BAYRAK:
                gorunen_tahta[r][c] = KAPALI
                bayrak_sayisi -= 1
            else:
                print("Açık hücreye bayrak konulamaz.")
            continue

        if gorunen_tahta[r][c] == BAYRAK:
            print("Bu hücrede bayrak var. Açmak için önce 'b' ile bayrağı kaldırın.")
            continue
        if gorunen_tahta[r][c] != KAPALI:
            print("Bu hücre zaten açık.")
            continue

        if ilk_hamle:
            mayinlari_yerlestir(gercek_tahta, mayin_sayisi, r, c)
            sayilari_hesapla(gercek_tahta)
            ilk_hamle = False

        hayatta = hucre_ac(gercek_tahta, gorunen_tahta, r, c)
        if not hayatta:
            mayinlari_goster(gercek_tahta, gorunen_tahta, patlayan=(r, c))
            tahta_yazdir(gorunen_tahta, mayin_sayisi - bayrak_sayisi)
            print("Mayına bastın! Oyun bitti. (*: Mayın, X: Patlayan, !: Yanlış bayrak)")
            return

        if kazandi_mi(gercek_tahta, gorunen_tahta):
            for i in range(boyut):
                for j in range(boyut):
                    if gercek_tahta[i][j] == MAYIN:
                        gorunen_tahta[i][j] = BAYRAK
            tahta_yazdir(gorunen_tahta, 0)
            print("Tebrikler! Tüm güvenli hücreleri açtın ve oyunu kazandın.")
            return


def main():
    while True:
        oyun_baslat()
        tekrar = input("\nTekrar oynamak ister misin? (e/h): ").strip().lower()
        if tekrar != "e":
            print("Görüşmek üzere!")
            break


if __name__ == "__main__":
    main()
