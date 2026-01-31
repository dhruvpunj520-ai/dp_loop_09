n=int(input("Enter the value of n:"))
fact=1
if n<0:
    print("Invalid input")
else:
    for i in range(1,n+1):
        fact=fact*i
print("Enter the value of factorial: ",fact)
    
