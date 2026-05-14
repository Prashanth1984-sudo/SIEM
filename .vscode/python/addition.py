num1=int(input("enter first number:"))
num2=int(input("enter second number:"))
while num2!=0:
     carry=num1&num2
     num1=num1^num2
     num2=carry<<1
print("sum:",num1)
