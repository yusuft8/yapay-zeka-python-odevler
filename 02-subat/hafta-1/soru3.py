#•	Kullanıcının yaşını girerek kaç yıl sonra 100 yaşına ulaşacağını hesaplayan bir fonksiyon yazın.

def kac_yil_sonra_100(yas):
    return 100 - yas  

yas = int(input("Yaşınızı giriniz: "))
sonuc = kac_yil_sonra_100(yas)
print(f"{sonuc} yıl sonra 100 yaşına ulaşacaksınız.")
