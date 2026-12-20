try:
    a = int(input("Enter num 1"))
    b = int(input("Enter num 2"))
    c=a/b
except ValueError:
    print("Value Error")
except ZeroDivisionError:
    print("Div Error")
else:
    print(c) # this will run if try succeeded

finally:
    print("Clean memory")
