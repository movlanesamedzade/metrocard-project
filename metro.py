balance =0
pin = "1234"
attempts = 0
while attempts < 3
    user_pin = input("Pin daxil et : ")
    if user_pin == pin:
        print("Giriş uğurludur!")
        break
    else: 
        attempts += 1
        print("Yanlış pin!")
        
if attempts =3
    print(" Proqram Dayandı !")
    exit()
    
while True:
    print("\n1. Balansı göstər")
    print("2. Balans artır")
    print("3. Gediş et")
    print("0. Çıxış")

    secim = input("Seçim et: ")

    if secim == "1":
        print("Balans:", balance)

    elif secim == "2":
        mebleg = float(input("Məbləğ daxil et: "))
        if mebleg > 0:
            balance += mebleg
            print("Yeni balans:", balance)
        else:
            print("Yanlış məbləğ!")

    elif secim == "3":
        if balance >= 0.40:
            balance -= 0.40
            print("Keçid edildi. Balans:", balance)
        else:
            print("Balans kifayət deyil!")

    elif secim == "0":
        print("Çıxış edildi")
        break

    else:
        print("Yanlış seçim!")
        