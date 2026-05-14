n=int(input())
arr=list(map(int,input().split()))
count=0
ct=0
for i in arr:
    if i%2==0:
        count+=i
    if i%2!=0:
        ct+=i
print("even",count)
print("odd",ct)
