## WAP to input salary from employee and calculate income tax where,

salary = float(input("Enter a employee salary :"))

if salary >0 and salary <= 500000:
        print("Tax is 0%")
elif salary >500000 and salary <= 1000000:
        tax = salary*10/100
        print("Tax is :",tax)
elif salary >1000000 and salary <= 2000000 :
        tax = salary*12.5/100
        print("Tax is :",tax)
elif salary >2000000 and salary<= 3000000 :
        tax = salary*15/100
        print("Tax is :",tax)
elif salary >3000000 and salary <= 4000000 :
        tax = salary*20/100
        print("Tax is :",tax)
elif salary > 4000000 and salary <= 4500000 :
        tax = salary*30/100
        print("Tax is :",tax)
else :
        print("Invalid Tax :")