#•	Kullanıcının notunu alarak aşağıdaki not sistemine göre harf notunu hesaplayın:
x = int(input("Bir sayi giriniz: "))

if x<=100 and x>=90:
    print("Harf notunuz A")
elif x<=89 and x>=80:
    print("Harf notunuz B")
elif x<=79 and x>=70:
    print("Harf notunuz C")
elif x<=69 and x>=60:
    print("Harf notunuz D")
elif x<=59 and x>=0:
    print("Harf notunuz F")
else :
    print("Hatalı not girişi")