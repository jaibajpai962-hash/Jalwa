'''Write a Python program to calculate an electricity bill:
Units consumed	Rate
0 –100	    ₹5/unit
101–200	    ₹7/unit
201–300	    ₹10/unit
Above 300	₹12/unit

For now, use the rate of the applicable slab for all consumed units.'''

unit = int(input("Enter units of electricity :"))

if unit >= 0 and unit <= 100 :
    bill = unit *5
elif unit > 100 and unit <= 200 :
    bill = unit *7
elif unit > 200 and unit <= 300 :
    bill = unit *10
else :
    bill = unit *12

print ("Total Bill :",bill)

'''Level 2 – Nested if-else
  Write a Python program:
1. Ask the user's age.
2. If age is 18 or above, ask for qualification.
3. If qualification is "graduate", print "Eligible for Job".
4. Otherwise print "Degree Required".
5. If age is below 18, print "Age Requirement Not Met".'''


age = int(input("Enter user age: "))

if age >= 18:
    qualification = input("Enter qualification: ")

    if qualification.lower() == "graduate":
        print("Eligible for job")
    else:
        print("Degree required")
else:
    print("Age requirement not met")

'''Write a program with these conditions:
- Input Maths marks.
- Input Python marks.
- If both marks are 40 or above → Pass.
- Otherwise → Fail.'''

math = int (input("Enter  Math Marks :"))
python = int (input("Enter Python Marks :"))

if math >=40 and python >=40 :
    print("Pass.......:")
else :
    print("Fail ......:")

'''Q4 – Logical OR
Electricity Connection Checker

Write a program:
- Input a number.
- If the number is divisible by 3 OR 5, print "Accepted".
- Otherwise print "Rejected".'''

n = int(input("Enter a no :"))

if (n%3==0 or n%5 == 0):
    print("Accepted :")
else :
    print ("Rejected :")

'''Q5 – Membership Operator (in)

Given this list:
fruits = ["apple", "mango", "banana", "orange"]

Your task:

    Ask the user to enter a fruit name.

    Check whether that fruit exists in the list.

    If present, print "Fruit Available".

    Otherwise, print "Fruit Not Available".'''    

fruits = ["apple", "mango", "banana", "orange"]

fname = input("Enter fruit name :")

if fname in fruits :
    print("Fruit Available :")
else :
    print("fruit not availablle :")