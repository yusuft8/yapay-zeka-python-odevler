#•	Bir liste içindeki tekrar eden elemanları kaldıran bir program yazın.



# Tekrar edenleri kaldırmak için set fonksiyonu kullanılır
liste = [1, 2, 1, 34, 5, 778, 34, 5, 6, 56, 1]
liste = list(set(liste))
print(liste)