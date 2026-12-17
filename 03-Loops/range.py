## WAP to print 1,2,3,4.............20

for i in range (1,21) :
    print(i,end=",")

## WAP to print 2,4,6,8.............20

print()
for i in range(2,21,2):
    print(i,end=",")
print()

## WAP to print 2,4,6,8.............1024
''''
for i in range(1,513):
    print(i*2, end=",")'''


##   WAP to print 5,11,17,23.............65

for i in range (5,66,6):
    print(i,end=",")
print()

##WAP to print  0.5,1,1.5.............5

i = 0.5

while i<= 5:
    print(i)
    i=i+0.5


## Wap to print 1,4,9.............81

for i in range (1,10) :
    print(i*i,end=",")
print("----------------")

## WAP to print 1,11,111,1111,11111

n = 0
for i in range(1,6):
    n = n*10+1
    print(n,end=",")
print()
print()

## WAP to print 0,7,26,63.......p terms

p = int(input("Enter a no:"))

for i in range (1,p+1):
    print(i*i*i-1,end=",")
print()
print()

## Wap to print 0,3,8,15,24................to n terms

n = int(input("Enter a no:"))

for i in range (1,n+1):
    print(i*i-1,end=",")
print()
print()

## WAP to print 9,1,8,2,7,3,6,4,5,5

a =9
b =1

for i in range (1,6):
    print(a,end=",")
    print(b,end=",")
    a = a-1
    b = b+1