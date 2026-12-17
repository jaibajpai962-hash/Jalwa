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

## Print numbers from 10 to 1 in reverse order.

for i in range (21,0,-1) :
    print(i)

## 20 se 1 tak reverse counting print karo, but only odd numbers.

for i in range(20,0,-1):
    if(i%2!=0) :
        print(i)

## Print numbers from 1 to 10 using a while loop.
i =1

while i <= 10 :
    print(i)
    i= i+1

## Table of n no...

n =  int(input("Enter a no:"))
i=1
while (i <=10):
    print(n,"x",i,"=",n*i)
    i= i+1