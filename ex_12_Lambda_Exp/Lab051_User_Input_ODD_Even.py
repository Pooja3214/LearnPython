# Write a program to calcuclate even and odd

n1= int(input("Enter the number: "))
check= lambda n1: "Even" if n1 % 2==0 else "Odd"
result= check(n1)
print(result)

print((lambda n: "Even" if n % 2==0 else "Odd")(int(input("Enter the number"))))

import math
op= lambda: math.pow(int(input("Enter the number")),2)
print(op())