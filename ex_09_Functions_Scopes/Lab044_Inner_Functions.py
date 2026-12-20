def outer_function():
    var1=20

    def inner_function1():
        var2=78
        print(var2)

    def inner_function2():
        var1=100
        print(var1)

    inner_function1()
    inner_function2()

outer_function()