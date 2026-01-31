
def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact = fact * i
    return fact
n = int(input("Enter value of n: "))
r = int(input("Enter value of r: "))
if r > n or n < 0 or r < 0:
    print("Invalid input")
else:
    ncr = factorial(n) // (factorial(r) * factorial(n - r))
    npr = factorial(n) // factorial(n - r)
    print("nCr =", ncr)
    print("nPr =", npr)
