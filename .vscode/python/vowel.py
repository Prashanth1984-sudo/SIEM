txt=input("Enter the Text:")
vowels="aeiou"
count=0
txt=txt.lower()
for char in txt:
    if char in vowels:
        count+=1
print(count)