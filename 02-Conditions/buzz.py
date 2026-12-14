## Write a program to input a number and check if the given number is a buzz number or not ?

n = int(input("Enter a no:"))

if (n%7 == 0 or n %10==7) :
    print ("Buzz no:",n)
else :
    print("Not a Buzz no:",n)

## Write a program to input a character and check if the given character is vowel or consonant ?

c = input("Enter a character :")

if c in 'aeiouAeiou' :
    print("Vowel :",c)
else :
    print("Consonant :",c)

## 12. Write a program to input sales if sales is greater than 200000 calculate 5% tax otherwise no tax ?

sales = int (input("Enter sales :"))

if sales < 200000 :
    tax = (sales *5/100)
    print("Sales :", sales)
else :
    print("NO tax:", sales)