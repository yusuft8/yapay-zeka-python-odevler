
# print("2.video uygulama")
# faiz = 1.59
# vade = "12"
# krediAdi = "Kredi"

# print(type(faiz))
# print(type(vade))
# print(type(krediAdi))

# print(int (vade)+12)

# faiz = str(faiz)
# print(type(faiz))


# #---------------input parametresi
# print("-----------------------------")

# vade = input("İstesiğiniz vade sayisini giriniz:")
# print (vade)
# vade =+1
# print("{vadeSayisi}".format(vadeSayisi = vade))

# isim = "Yusuf"
# metin = "Merhaba {name}".format(name = "Melih")
# print(metin)

# metin = f"Hosgeldin {isim}"
# print(metin)
 
# listeler döngüler

animals = ["cat","dog","horse","bird",8,False]
print (animals)
print(type(animals))

print(len(animals))
#eklmek için append
animals.append("snake")
print(animals)
#silmek için pop
animals.pop()
print(animals)
#istenilen değeri silmek için remove
animals.remove("cat")
print(animals)
#birden fazla değer eklemek
animals.extend(["cat","zebra"])
print(animals)

#for
for i in range(5,45):
    print(i)
 
for i in range (100,501,200):
    print(i)

for animals in animals:
    print(animals)
print("-------------------------------")

#while
x=2
while x!=12:
    x+=2
    print(x)

print("-------------------------------")
while True:
    print (x)
    break 

print("-------------------------------")

#fonksiyonlar

fiyat=200
indirim = 40

def hesapla():
    print(fiyat-indirim)

hesapla()

def hesaplaparatmetre(fiyat,indirim):
    print(fiyat-indirim)

hesaplaparatmetre(300,100)

def sayhello(name):
    print(f"Merhaba {name}")

# name = input ("isminizi giriniz:")
# sayhello(name)

def calAndReturn(fiyat,indirim):
    return fiyat-indirim

newFiyat = calAndReturn(150,20)
print(newFiyat)


#VİDEO 3

class Human:
    name = "Ahmet"

    def __init__(self):
        print("Human instance üretildi")
        
    def __str__(self):
        return f"str fonksiyonundan dönen değer : {self.name}"
    
    def talk(self,ste):
        print(f"{self.name} {ste}")   
    def walk(self):
        print("İNSAN YÜRÜR")


human_1 = Human()
human_1.name="Yusuf"
human_1.talk("SELAM")

print(human_1)