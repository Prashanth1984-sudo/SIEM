a = 0
b = 1
print("Enter the number of terms in the Fibonacci series:")
n = int(input())
for i in range(1, n):
        c = a + b
        print(c, end=" ")
        a = b
        b = c
