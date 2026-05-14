#A number is equals to its divisors are called as perfect number
#for example,the number=6 divsors are 1,2,3 and 6 then 1+2+3=6 
#some perfect numbers are 6,28,496 etc
num=int(input("enter the number:"))
sum=0
for i in range(1,num):
     if num%i==0:
          sum=sum+i
if sum==num:
     print(num,"is a perfect number")
else:
     print(num,"is not a perfect number")