##WAP a program to input time in second and convert into Hours, min and second.

sec = float(input("Enter seconds :"))

hr = sec//3600
a = sec %3600
print("hour:",hr,a)
m = a//60
s = a%60
print("min :",m,"seconds :",sec)