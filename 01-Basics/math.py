math = float(input("Enter math marks :"))
hindi = float(input("Enter hindi  marks :"))
sst = float(input("Enter sst marks :"))
science = float(input("Enter science marks :"))
english = float(input("Enter english marks :"))

print ("Marks :",math,hindi,english,sst,science)
total = math+hindi+sst+science+english
avg = total/5
percentage = avg*100

print (" Average Marks :",avg,"Percentage Marks :",percentage,"Total Marks :",total)

