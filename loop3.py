s1=input("Enter the string 1: ")
l=0
d=0
for ch in s1:
    if ('a'<=ch<='z') or ('A'<=ch<='Z'):
         l+=1
    elif '0'<=ch<='9' :
        d+=1
print("alphabet: ",l)
print("digits: ",d)
   
