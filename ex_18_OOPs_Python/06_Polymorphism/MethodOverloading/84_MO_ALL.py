class Person:
#    Python: Does not support traditional method overloading directly. 
#    If you define the same method multiple times, the latest definition overrides the previous one.
   
    def say_name(self, name):
        print("Hi", name)

    def say_name(self, name, lastname="Dutta"):
        print("Hi,", name, lastname)

t=Person()
t.say_name("Dutta")
