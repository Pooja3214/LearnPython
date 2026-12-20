# Python has no special built-in main() function—instead, it uses the 
# if __name__ == "__main__"

def f1():
    print("f1")

def f2():
    print("f2")

def f3():
    print("f3")

def main():
    print("Hi Pooja")

if __name__ == "__main__" :
    main()
    f1()
    f2()
    f3()