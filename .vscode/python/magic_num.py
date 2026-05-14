num = int(input("Enter a number: "))

if num == 0:
    result = 0
else:
    result = (abs(num) - 1) % 9 + 1

print("Digital Root:", result)

if result == 1:
    print("Magic number")
else:
    print("Not a magic number")
