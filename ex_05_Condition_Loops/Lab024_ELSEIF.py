# Find the positive number is even or odd

num= int(input("ENter number\n"))
# s= str(input("Enter name\n")).strip()
# print(s)

if num>0:
    if num%2==0:
        print("Even number")
    else:
        print("Odd number")
else:
    print("Negative number!")