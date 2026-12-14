''' WAP to input call and calculate telephone bill where,
0 to 100 call - 2Rs/call
Next 100 Call - 1.5Rs/call
Next 100 Call - 1Rs/call
After 300 call - .50Rs/call'''

call = float(input("Enter a no. of call :"))

if call >0 and call <=100 :
    bill = call *2
    print("Total bill :",bill)
elif call >100 and call <=200 : 
        bill = call *1.5
        print("Total bill :",bill)
elif call >200 and call <=300 : 
        bill = call *1
        print("Total bill :",bill)
elif call >300 : 
        bill = call *0.5
        print("Total bill :",bill)
else :
       print("Wrong Input :")

'''WAP to input no of working days in year and calculate yearly salary where,
0 to 100 days - Rs. 500 per day
101 to 200 days - Rs. 1000 per day
201 to 300 days - Rs. 1500 per day
301 to 365 days - Rs. 2000 per day
After 365 days - Wrong Input'''

days =  int(input("Enter a working days :"))

if days >0 and days <= 100 :
       salary = days*500
       print("Salary :",salary)
elif days >100 and days <= 200 :
       salary = days*1000
       print("Salary :",salary)
elif days >200 and days <= 300:
       salary = days *1500
       print("Salary :",salary)
elif days >300 and days <= 365:
       salary = days *2000
       print("Salary :",salary)
else :
       print("Wrong Input :")

'''WAP to input salary from employee and calculate income tax where,
0 to 5L - 0%
Next 10L - 10%
Next 10L - 12.5%
Next 10L - 15%
Next 10L - 20%
After 45L - 30%'''

salary = int(input("Enter a salary :"))

if salary >0 and salary <= 500000 :
       tax = 0
       print ("Tax :",tax)
elif salary >500000 and salary <= 1500000 :
       tax = salary*10/100
       print("Tax :",tax)

elif salary >1500000 and salary <= 2500000 :
       tax = salary*10/100
       print("Tax :",tax)