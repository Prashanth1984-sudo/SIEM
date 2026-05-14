arr=list(map(int,input("Enter the array:").split()))
target_sum=int(input())
for i in range(len(arr)):
    for j in range(i+1,len(arr)):
        if arr[i]+arr[j]==target_sum:
            print(f"Pair:({arr[i]},{arr[j]})")