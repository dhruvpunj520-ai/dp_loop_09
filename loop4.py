n=int(input("Enter th number: "))
#Prime
count=0
for i in range(1,n+1):
    if n%1==0:
        count+=1
if count==0:
    print("Prime number")
else:
    print("Not a prime number")
    
#Perfect
sum=0
for i in range(1,n):
    if n%i==0:
        sum+=i
if sum ==n:
    print("perfect number")
else:
    print("Not a prfect number")

#Armstrong
temp=n
digits=len(str(n))
sum=0
while temp>0:
    r=temp%10
    sum+=r**digits
    temp//=10
if sum==n:
    print("Armstrong number")
else:
    print("Not an Armstrong number")

#Palindrome
temp=n
rev=0
while temp>0:
    r=temp%10
    rev=rev*10+r
    temp//=10
if rev==n:
    print("Palindrome number")
else:
    print("Not a palindrome")

#Automorphic
square=n*n
if str(square).endswith(str(n)):
    print("Automorphic number")
else:
    print("Not an automorphic number")
