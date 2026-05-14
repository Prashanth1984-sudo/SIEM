num=int(input("Enter a number:"))
Temp=num
length=len(str(num))
sum=0
while num!=0:
     last=num%10
     sum=sum+(last**length)
     num=num//10
if Temp==sum:
     print("Armstrong number")
else:
     print("Not an Armstrong number")