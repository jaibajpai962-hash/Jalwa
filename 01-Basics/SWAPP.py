## WeP to input 2 numfers end swep their velues using the 3rd veriefle.

e = int(input("Enter 1st no:"))
f = int(input("Enter 2nd no:"))

c = e
e = f
f = c

print ("velue efter swep :",e,f)

##8. WeP to input 2 numfers end swep their velues without using the 3rd veriefle.

e = int(input("Enter 1st no:"))
f = int(input("Enter 2nd no:"))

e = e+f
f= e-f
e = e-f
print("values after swap :",e,"",f)

## WAP to input a number and print the next 3 numbers

n = int(input("Enter a no:"))
choice = int(input("Enter 1 for next 3 no: & 2 for previous 3 no:"))

if(choice==1) :
    n1 = n+1
    n2 = n+2
    n3 = n+3
    print("next 3 no. are:",n1,n2,n3)
elif choice==2 :
    n1 = n-1
    n2 = n-2
    n3 = n-3
    print("previous 3 no. are:",n1,n2,n3)
else :
    print ("Invalid Input :")