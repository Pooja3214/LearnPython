user_age = int(input("Enter your age\n"))

if user_age>=18:
    print("Yes, you can vote")
else:
    print("No, can't vote")

print("Yes, you can vote" if user_age>=18 else "No, can't vote")