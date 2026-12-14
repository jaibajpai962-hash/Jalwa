'''WAP to input age and gender "M,F" of user than discount amount
gender age discount
M <60 20%
m >=60 30%
F <60 15%
f >=60 25%'''

gender = input("Enter gender of user :")
age = int(input("Enter a age of user :"))

if gender == 'M' or gender == 'm' :
    if age < 60 :
        print ("20% discount :")
    else :
        print ("30 % discount :")

elif gender == 'f' or gender =='F' :
    if age < 60 :
        print("15 % discount :")
    else :
        print("25 % discount :")