'''WAP to input percentage from user and print division where,
0 to 32 -Fail
33 to 44 - Third
45 to 59 - Second
60 to 74 - First
75 to 100 - Honours
Otherwise - Wrong Percentage'''

per = int (input("Enetr percentage :"))

if per >= 0 and per <= 32 :
    print("FAIL :")
elif per >= 33 and per <= 44 :
    print ("Third :")
elif per >= 45 and per <= 59 :
    print("SECOND :")
elif per >= 60 and per <= 74 :
    print("First :")
elif per >= 75 and per <= 100 :
    print("HONOURS :")
else :
    print("Wrong Input :")