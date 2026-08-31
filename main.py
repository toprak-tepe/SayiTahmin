import random

def oyun(min_sayi, max_sayi):
    tutulansayi = random.randint(min_sayi, max_sayi)
    return tutulansayi

def kontrol(tahmin, tutulansayi):
    if tahmin < tutulansayi:
        print("Daha Büyük Bir Sayı!")
    elif tahmin > tutulansayi:
        print("Daha Küçük Bir Sayı!")
    else:
        print("Bildin!")

to = "y"
skor = 0

while to == "y":

    zorluk = input("1-Kolay 2-Orta 3-Zor: ")

    while zorluk != "1" and zorluk != "2" and zorluk != "3":
        print("HATALI GİRİŞ!")
        zorluk = input("1-Kolay 2-Orta 3-Zor: ")

    if zorluk == "1":
        tahmin = 0
        deneme = 0
        tahminler = []
        print("3 DENEMEDE 1 VE 10 ARASINDAKİ SAYIYI BUL!")
        tutulansayi = oyun(1, 10)

        while tahmin != tutulansayi and deneme < 3:
            try:
                print("Tahmin geçmişin:", tahminler)
                tahmin = int(input("Tahmin: "))
            except ValueError:
                print("Lütfen sayı gir!")
            else:
                kontrol(tahmin, tutulansayi)
                deneme = deneme + 1
            if tahmin > 10 or tahmin < 1:
                print("HATALI GİRİŞ! 1-10 arasında bir sayı gir.")
                deneme = deneme - 1
            else:
                tahminler.append(tahmin)

            if deneme == 3 and tahmin != tutulansayi:
                print("Kaybettiniz! Cevap: " + str(tutulansayi))
                to = input("Tekrar oynamak ister misin? (y/n): ").lower()

    elif zorluk == "2":
        tahmin = 0
        deneme = 0
        tahminler = []
        print("5 DENEMEDE 1 VE 100 ARASINDAKİ SAYIYI BUL!")
        tutulansayi = oyun(1, 100)
        while tahmin != tutulansayi and deneme < 5:
            try:
                print("Tahmin geçmişin:", tahminler)
                tahmin = int(input("Tahmin: "))
            except ValueError:
                print("Lütfen sayı gir!")
            else:
                kontrol(tahmin, tutulansayi)
                deneme = deneme + 1
            if tahmin > 100 or tahmin < 1:
                print("HATALI GİRİŞ! 1-100 arasında bir sayı gir.")
                deneme = deneme - 1
            else:
                tahminler.append(tahmin)

            if deneme == 5 and tahmin != tutulansayi:
                print("Kaybettiniz! Cevap: " + str(tutulansayi))
                to = input("Tekrar oynamak ister misin? (y/n): ").lower()

    elif zorluk == "3":
        tahmin = 0
        deneme = 0
        tahminler = []
        print("7 DENEMEDE 1 VE 1000 ARASINDAKİ SAYIYI BUL!")
        tutulansayi = oyun(1, 1000)

        while tahmin != tutulansayi and deneme < 7:
            try:
                print("Tahmin geçmişin:", tahminler)
                tahmin = int(input("Tahmin: "))
            except ValueError:
                print("Lütfen sayı gir!")
            else:
                kontrol(tahmin, tutulansayi)
                deneme = deneme + 1
            if tahmin > 1000 or tahmin < 1:
                print("HATALI GİRİŞ! 1-1000 arasında bir sayı gir.")
                deneme = deneme - 1
            else:
                tahminler.append(tahmin)

            if deneme == 7 and tahmin != tutulansayi:
                print("Kaybettiniz! Cevap: " + str(tutulansayi))
                to = input("Tekrar oynamak ister misin? (y/n): ").lower()

    if tutulansayi == tahmin:
        if zorluk == "1":
            skor = skor + 10
        if zorluk == "2":
            skor = skor + 20
        if zorluk == "3":
            skor = skor + 30
        print("Skorun: " + str(skor))
        to = input("Tekrar oynamak ister misin? (y/n): ").lower()

    while to != "y" and to != "n":
        print("HATALI GİRİŞ!")
        to = input("Tekrar oynamak ister misin? (y/n): ").lower()