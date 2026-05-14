def count(n):
    count=0
    primes=[2,3,5,7]
    for i in str(n):
        if int(i) in primes:
            count+=1
    return count
n=int(input())
print(count(n))
