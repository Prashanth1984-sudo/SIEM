# num=int(input("Enter a number:"))
# for i in range(2,int(num**0.5)+1):
#     if num%i==0:
#         print("Not Prime")
#         break
# else:
#     print("Prime")
num=int(input())
factors=[]
for i in range(1,num+1):
    if num%i==0:
        factors.append(i)
if len(factors) == 2:
    print("Prime")
else:
    print("Not Prime")