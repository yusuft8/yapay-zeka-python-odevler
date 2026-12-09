
def asal_mi(x):
    sayac = 0
    for i in range(1,x+1):
        if x % i == 0:
            sayac = sayac + 1
        
    if sayac==2:
        print(f"{x} Bir asal sayidir")

    else:
        print(f"{x} Bir asal sayi değildir")

asal_mi(7)   
asal_mi(10)
asal_mi(723321)   
asal_mi(109)  
