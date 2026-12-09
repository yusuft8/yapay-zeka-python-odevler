#•	Kullanıcıdan 5 adet sayı alarak bir listeye ekleyin ve bu listenin toplamını, ortalamasını, en büyük ve en küçük elemanını bulun.

 
a = [] 

for i in range(5):  
    n=int(input("Bir sayı giriniz: "))
    a.append(n)  

toplam = sum (a)
min = min(a)
max = max(a)
ortalama = sum(a) / len(a)

print(f"Min değeri={min}")
print(f"Max değeri={max}")
print(f"Toplamı ={toplam}")
print(f"Ortalama değeri={ortalama}")







# fonksiyonları kendimde yazdım
# max =-9999999999999999
# min = 9999999999999999
# toplam = 0
# for i in range(5):
#     if a[i]<min:
#         min = a[i]
#     if a[i]>max:
#         max = a[i]
#     toplam+=a[i]
# ortalama= toplam/5
# print(a) 
# print(f"Min değeri={min}")
# print(f"Max değeri={max}")
# print(f"Toplamı ={toplam}")
# print(f"Ortalama değeri={ortalama}")
