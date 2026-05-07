text=input("Enter a string:")
char_count={}
for ch in text:
    if ch in char_count:
        char_count[ch]+=1
    else:
        char_count[ch]=1
print("zcharacter count dictionary:")
print(char_count)
print("Total number of characters:",len(text))