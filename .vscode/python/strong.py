num=int(input("enter a number:"))
sum=0
temp=num
fact=1
while(num>0):
     digit=num%10
     for i in range(1,digit+1):
             fact=fact*i
             sum=sum+fact
if(sum==num):
       print(num,"is a strong number")
else:
       print(num,"is not a strong number")
       