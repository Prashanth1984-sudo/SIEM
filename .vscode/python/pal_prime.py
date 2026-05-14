num=int(input("Enter a number: "))
original=num
rev=0
temp=num
while temp>0:
    rem=temp%10
    rev=rev*10+rem
    temp//=10
pal=(rev==original)
prime=True
if original<2:
    prime=False
else:
    for i in range(2,int(original**0.5)+1):
        if original%i==0:
            prime=False
            break
if pal and prime:
    print("yes")
else:
    print("no")