name = input("Enter persons name:")
age = int(input("Enter persons age:"))
weight = int(input("Enter persons weight:"))
if age>=18 and age<=65 and weight>=50:
    print("person eligible for donation")
else:
    print("person not eligible for donation")