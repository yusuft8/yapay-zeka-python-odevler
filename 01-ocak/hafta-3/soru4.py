#•	1’den 100’e kadar olan tüm asal sayıları bulan bir program yazın.
s=0
for i in range(2,101):
    for k in range(2,i):
        if(i%k==0):
            s+=1
    if s==0:
        print(i)
    s=0
