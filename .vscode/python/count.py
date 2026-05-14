str=input("Enter the string: ")
count=0
freq=[]
for char in str:
    if str.count(char) >= 1 and char not in freq:
        freq.append(char)
    count += 1  
    char_count = str.count(char)
    print("Character:", char, "Count:", char_count)
print("Total characters:", count)
print("Unique characters:", len(freq))
