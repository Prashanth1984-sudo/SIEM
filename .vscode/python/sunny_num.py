num=int(input("Enter a number: "))
sunny_num=num+1
for i in range(1,num+1):
    if i**2==sunny_num:
        print("Sunny Number")
        break
else:
    print("Not a Sunny Number")