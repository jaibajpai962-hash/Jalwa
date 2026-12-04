## WAP to make a calculator :

a = int(input("Enter 1st no:"))
b = int(input("Enter 2nd no:"))

print("Enter choice : '1' for 'ADD' , '2' for 'SUB' , '3' for 'DIVISION' , '4' for 'Multiplication'")
choice = int(input("Enter choice , like 1,2,3,4  :"))

if choice == 1 :
    print("Addition :",a+b) 
elif choice == 2 :
    print("Subtrction :",a-b)
elif choice == 3 :
    print("Division :",a//b)
elif choice == 4 :
    print("Multiply :",a*b)
else :
    print("Wrong Input :")
