N=int(input("Enter the number of natural numbers: "))
if N<=0:
    print("Invalid input")
else:
    for i in range(N,0,-1):
        print(i,end=" ")
