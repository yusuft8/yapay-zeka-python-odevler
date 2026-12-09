with open("dosya.txt", "w") as f:
    ad = input("Adınızı giriniz: ")
    f.write("Ad: " + ad + "\n")

    yas = input("Yaşınızı giiriniz: ")
    f.write("Yaş: " + yas + "\n")

    il = input("Yaşasiğiniz ili giriniz: ")
    f.write("İl: " + il + "\n")

    dy = input("Doğum yılınızı giriniz: ")
    f.write("Doğum Yili: " + dy + "\n")

    okul = input("Okulunuzu giriniz: ")
    f.write("Okul: " + okul + "\n")

with open("dosya.txt", "r") as f:
    metin = f.read()
    print(metin)
