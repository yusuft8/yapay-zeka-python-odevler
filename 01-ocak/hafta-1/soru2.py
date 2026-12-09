sayi1 = int(input("1. Sayıyı giriniz: "))
sayi2 = int(input("2. Sayıyı giriniz: "))

print(f"Toplamları = {sayi1 + sayi2}")
print(f"Farkları = {sayi1 - sayi2}")
print(f"Çarpımları = {sayi1 * sayi2}")

if sayi2 == 0:
    print("Bir sayı sıfıra bölünemez")
else:
    print(f"Bölümü = {sayi1 / sayi2}")
