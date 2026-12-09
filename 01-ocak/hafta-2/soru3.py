#•	Kullanıcının yaşına göre hangi yaş grubunda olduğunu bulan bir program yazın:


x = int(input("Yaşınızı giriniz: "))

if  x<=12:
    print("Çocuk yaş grubundasınız")
elif x<=19 and x>=13:
    print("Genç yaş grubundasınız")
elif x<=59 and x>=20:
    print("Yetişkin yaş grubundasınız")
elif x>=60 :
    print("Yaşlı yaş grubundasınız")
