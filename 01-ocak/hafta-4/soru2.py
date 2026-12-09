#Kullanıcıdan aldığı kelimeleri bir listeye ekleyerek ters sıralayan bir program yazın.

text=[]
reverse_text= []
x = int(input("Kaç kelime gireceksiniz:"))
for i in range(x):
    a= input("Bir cümle giriniz = ")
    text.append(a)
    reverse_text.append(a[::-1])


print(text)
print("Sırayı ters çevirme")
text.reverse()
print(text)
print("Kelimeleri ters çevirme")
print(reverse_text)
print("Kelimeleri ve sırayı ters çevirme")
reverse_text.reverse()
print(reverse_text)
