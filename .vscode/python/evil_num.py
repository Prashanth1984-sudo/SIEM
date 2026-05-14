num = int(input("Enter a number: "))
binary = bin(num)[2:]  
ones_count = binary.count('1')
print(f"Binary of {num} is {binary}")
if ones_count % 2 == 0:
    print("Evil Number")
else:
    print("Not an Evil Number")
