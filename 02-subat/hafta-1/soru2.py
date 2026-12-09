def palindrom(text, i=0):
    if i >= len(text) // 2: 
        return True
    if text[i] != text[len(text) - 1 - i]: 
        return False
    return palindrom(text, i + 1)  
text = input("Bir kelime girin: ")
if palindrom(text):  
    print(f'"{text}" bir palindromdur.')
else:
    print(f'"{text}" bir palindrom değildir.')
