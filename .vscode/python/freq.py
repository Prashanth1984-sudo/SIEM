arr=list(map(int,input("Enter the array: ").split()))
freq={}
for i in arr:
    if i  in freq:
        freq[i]+=1
    else:
        freq[i] = 1
for i in freq:
    print("Element:", i, "Frequency:", freq[i])