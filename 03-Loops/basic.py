## WAP to print your name 5 times 

for i in range (1,6):
    print("Jai :")


## WAP to print 1 to N number counting 

n = int(input("Enter a no:"))

for i in range (1,n+1) :
    print(i)

## WAP to print the sum of 1 to 10 

sum =0

for i in range (1,11) :
    sum = sum+i
    print(sum)

print("Sum of 1 to 10 :", sum)

## WAP to print the table of 5 

for i in range (1,11)  :
    print("Table of 5 :",5*i)

## ## WAP to print the table of N

n = int(input("Enter a no:"))

for i in range (1,11) :
    print(n,"x",i,"=",n*i)

## WAP to print the factorial of the Given Number 

n =5
f = 1


for i in range (1,n+1) :
    f = f*i

print("Factorial :",f)

## WAP to print the sum of odd number from 1 to 10

total =0

for i in range (1,11,2):
    total = total+i

print("Sum :",total)