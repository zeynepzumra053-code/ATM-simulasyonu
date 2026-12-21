bakiye = 1000

while True:
    secim = input("\n1) Bakiye  2) Yatır  3) Çek  4) Çıkış: ")
    if secim == "4":
        break
    if secim == "1":
        print(f"Bakiye: {bakiye} TL")
    elif secim in ("2", "3"):
        try:
            tutar = int(input("Tutar: "))
        except ValueError:
            print("Geçersiz tutar.")
            continue
        if tutar <= 0:
            print("Tutar pozitif olmalı.")
        elif secim == "2":
            bakiye += tutar
        elif tutar > bakiye:
            print("Yetersiz bakiye.")
        else:
            bakiye -= tutar
