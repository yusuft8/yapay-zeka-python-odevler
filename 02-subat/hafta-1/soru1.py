#•	Girilen iki sayının toplamını, farkını, çarpımını ve bölümünü bulan bir hesap makinesi fonksiyonu yazın.


def topla(x,y):
    return x+y
def cikartma(x,y):
    return x-y
def bolme(x,y):
    if(y!=0):
        return x/y
    else:
        print("Hatalı işlem")
def carpma(x,y):
    return x*y

a = int(input("Birinci sayıyı giriniz: "))
b =  int(input("İkinci sayıyı giriniz: "))
print(topla(a,b))
print(cikartma(a,b))
print(carpma(a,b))
print(bolme(a,b))