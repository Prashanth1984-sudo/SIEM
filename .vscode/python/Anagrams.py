str1=input("Enter the firststring:")
str2=input("Enter the second string:")
if len(str1)!= len(str2):
    print("The two strings are not anagrams of each other")
else:
    freq1={}
    freq2={}
    for char in str1:
        if char in freq1:
            freq1[char]+=1
        else:
            freq1[char]=1
    for char in str2:
        if char in freq2:
            freq2[char]+=1
        else:
            freq2[char]=1
    if freq1 == freq2:
        print("The two strings are anagrams of each other")
    else:
        print("The two strings are not anagrams of each other")
