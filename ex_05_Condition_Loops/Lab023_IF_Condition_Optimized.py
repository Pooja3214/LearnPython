age = int(input("Enter the age\n").strip()) # trim()

if age<=0 or age>130:
    print("Enter valid age")
else:
    if age>=21:
        print("Yes, you can go")
    else:
        print("No, you can't go")
