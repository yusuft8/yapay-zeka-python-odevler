#•	Kullanıcıdan bir sayı alıp, bu sayının faktöriyelini hesaplayan bir program yazın.

x = int(input("Faktöriyeli hesaplanacak değeri giriniz: "))
i = 1
toplam = 1
while i != x+1:
    toplam*=i
    i+=1
print(toplam)