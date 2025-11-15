import json
import os

new_fayl = "bankamat.json"

def uqish():
    if not os.path.exists(new_fayl):
        print("Karta fayli topilmadi.")
        return {}
    try:
        with open(new_fayl, "r") as f:
            return json.load(f)
    except:
        print("Faylda xatolik mavjud.")
        return {}

def yozish(data):
    with open(new_fayl, "w") as f:
        json.dump(data, f, indent=4)

def boshlash():
    data = uqish()
    karta = input("16 xonali karta raqamini kiriting: ")

    if karta not in data:
        print("Bunday karta mavjud emas.")
        return
    
    card = data[karta]
    if card.get("blok", False):
        print("Karta bloklangan.")
        return

    for i in range(3):
        kod = input("Parolni kiriting: ")
        if kod == card.get("parol"):
            print("Xush kelibsiz!")
            break
        else:
            print(f"Noto'g'ri parol. Qolgan urinishlar: {2 - i}")
    else:
        print("Karta bloklandi.")
        card["blok"] = True
        yozish(data)
        return

    while True:
        print("""
======== Menyu ========
1. Balansni ko'rish
2. Balansga pul qo'shish
3. Balansdan pul yechish
4. Parolni o'zgartirish
5. SMS xizmatini yoqish
6. SMS xizmatini o'chirish
0. Chiqish
========================
""")
        tanlov = input("Tanlang: ")

        if tanlov == "1":
            print(f"Balansingiz: {card['hisob']} so'm")

        elif tanlov == "2":
            try:
                summa = int(input("Qo'shmoqchi bo'lgan summani kiriting: "))
                card["hisob"] += summa
                print(f"Balansingiz yangilandi: {card['hisob']} so'm")
            except ValueError:
                print("Iltimos, faqat raqam kiriting.")

        elif tanlov == "3":
            try:
                summa = int(input("Yechmoqchi bo'lgan summani kiriting: "))
                komissiya = summa * 0.01
                jami = summa + komissiya
                if card["hisob"] >= jami:
                    card["hisob"] -= jami
                    print(f"{summa} so'm yechildi (1% komissiya: {int(komissiya)} so'm)")
                    print(f"Qolgan balans: {int(card['hisob'])} so'm")
                else:
                    print("Balansingizda yetarli mablag' yo'q.")
            except ValueError:
                print("Iltimos, faqat raqam kiriting.")

        elif tanlov == "4":
            eski = input("Eski parolni kiriting: ")
            if eski == card["parol"]:
                yangi = input("Yangi parolni kiriting: ")
                card["parol"] = yangi
                print("Parol o'zgartirildi.")
            else:
                print("Eski parol noto'g'ri.")

        elif tanlov == "5":
            if card["sms_xizmati"]:
                print("SMS xizmati allaqachon yoqilgan.")
            else:
                card["sms_xizmati"] = True
                print("SMS xizmati yoqildi.")

        elif tanlov == "6":
            if not card["sms_xizmati"]:
                print("SMS xizmati allaqachon o'chirilgan.")
            else:
                card["sms_xizmati"] = False
                print("SMS xizmati o'chirildi.")

        elif tanlov == "0":
            print("Dasturdan chiqildi.")
            break

        else:
            print("Noto'g'ri tanlov.")

        yozish(data)

boshlash()
